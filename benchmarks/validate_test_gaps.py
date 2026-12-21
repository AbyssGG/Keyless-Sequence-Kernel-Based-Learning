"""Run registered KSKBL core shape, stress, and chunk-gradient checks."""

from __future__ import annotations

import argparse
import copy
import json
import platform
import statistics
import sys
import threading
import time
import traceback
from dataclasses import fields, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence, cast

import numpy
import psutil
import torch
from torch import nn

from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from kskbl.config import KSKBLConfig
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore
from kskbl.model import (
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)

CORE_NAMES = ("signature", "log_signature", "e2", "e4")
WIDTHS = (64, 128, 256, 512, 1024)
LENGTHS = (1024, 2048, 4096, 8192, 16384, 32768, 65536)
SOURCE_PATHS = (
    Path("benchmarks/validate_test_gaps.py"),
    Path("kskbl/core.py"),
    Path("kskbl/logsignature.py"),
    Path("kskbl/model.py"),
    Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
)
PROTOCOLS = {
    "TG-C01": "research/protocols/TG-C01-C03_SHAPE_SWEEPS.md",
    "TG-C02": "research/protocols/TG-C01-C03_SHAPE_SWEEPS.md",
    "TG-C03": "research/protocols/TG-C01-C03_SHAPE_SWEEPS.md",
    "TG-C04": "research/protocols/TG-C04_NUMERICAL_STRESS.md",
    "TG-C06": "research/protocols/TG-C06_CHUNK_GRADIENTS.md",
}


class _RssSampler:
    """Sample process resident memory while a validation case runs."""

    def __init__(self) -> None:
        self.process = psutil.Process()
        self.stop = threading.Event()
        self.start_bytes = 0
        self.peak_bytes = 0
        self.thread: threading.Thread | None = None

    def __enter__(self) -> _RssSampler:
        self.start_bytes = self.process.memory_info().rss
        self.peak_bytes = self.start_bytes

        def sample() -> None:
            while not self.stop.wait(0.005):
                self.peak_bytes = max(
                    self.peak_bytes, self.process.memory_info().rss
                )

        self.thread = threading.Thread(target=sample, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, *_: object) -> None:
        self.stop.set()
        if self.thread is not None:
            self.thread.join()
        self.peak_bytes = max(self.peak_bytes, self.process.memory_info().rss)


def _sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elif device.type == "xpu":
        torch.xpu.synchronize(device)


def _state_tensors(value: object) -> tuple[torch.Tensor, ...]:
    if isinstance(value, torch.Tensor):
        return (value,)
    if isinstance(value, (tuple, list)):
        return tuple(t for item in value for t in _state_tensors(item))
    if is_dataclass(value) and not isinstance(value, type):
        return tuple(
            tensor
            for field in fields(value)
            for tensor in _state_tensors(getattr(value, field.name))
        )
    return ()


def _finite(tensors: Sequence[torch.Tensor]) -> bool:
    return all(bool(torch.isfinite(tensor).all().item()) for tensor in tensors)


def _make_core(
    name: str,
    path_dim: int = 3,
    *,
    depth: int = 3,
    seed: int = 7,
) -> nn.Module:
    if name in ("signature", "signature_d2", "signature_d3"):
        actual_depth = (
            2
            if name == "signature_d2"
            else (3 if name == "signature_d3" else depth)
        )
        return TruncatedSignatureCore(path_dim=path_dim, depth=actual_depth)
    if name == "log_signature":
        return LogSignatureCore(path_dim=path_dim)
    if name == "e2":
        return SelectiveTensorSketchCore(
            path_dim=path_dim, sketch_dim=16, seed=seed
        )
    if name == "e4":
        return RecursiveSignature3TensorSketch(
            path_dim=path_dim, sketch_dim=16, seed=seed
        )
    raise ValueError(f"Unknown core: {name}")


def _device_memory(device: torch.device) -> tuple[int, int | None]:
    if device.type == "cuda":
        free, total = torch.cuda.mem_get_info(device)
        return int(free), int(torch.cuda.max_memory_allocated(device))
    if device.type == "xpu":
        props = torch.xpu.get_device_properties(device)
        total = int(getattr(props, "total_memory", 0))
        used = int(torch.xpu.memory_allocated(device))
        return max(total - used, total // 2), int(
            torch.xpu.max_memory_allocated(device)
        )
    return int(psutil.virtual_memory().available), None


def _reset_peak(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)
    elif device.type == "xpu":
        torch.xpu.reset_peak_memory_stats(device)


def _metadata(device: torch.device) -> dict[str, object]:
    result: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "logical_cpu_count": psutil.cpu_count(),
        "torch_intraop_threads": torch.get_num_threads(),
        "torch_interop_threads": torch.get_num_interop_threads(),
        "system_memory_bytes": psutil.virtual_memory().total,
        "device": str(device),
        "python_version": sys.version,
        "torch_version": torch.__version__,
        "numpy_version": numpy.__version__,
        "psutil_version": psutil.__version__,
        "cuda_runtime": torch.version.cuda,
        "cuda_available": torch.cuda.is_available(),
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    if device.type == "cuda":
        props = torch.cuda.get_device_properties(device)
        result["device_name"] = props.name
        result["device_total_memory_bytes"] = props.total_memory
        result["compute_capability"] = list(torch.cuda.get_device_capability())
    elif device.type == "xpu":
        props = torch.xpu.get_device_properties(device)
        result["device_name"] = props.name
        result["device_total_memory_bytes"] = getattr(
            props, "total_memory", None
        )
    return result


def _validate_device(device: torch.device) -> None:
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable in this environment.")
    if device.type == "xpu" and not torch.xpu.is_available():
        raise RuntimeError("Intel XPU is unavailable in this environment.")


def _timed_case(
    core: nn.Module,
    inputs: torch.Tensor,
    device: torch.device,
    repeats: int,
) -> dict[str, object]:
    forward_samples: list[float] = []
    backward_samples: list[float] = []
    finite = True
    state_bytes = 0
    output_shape: tuple[int, ...] = ()
    _reset_peak(device)
    with _RssSampler() as rss:
        for _ in range(repeats):
            _sync(device)
            start = time.perf_counter()
            with torch.inference_mode():
                output, state = cast(tuple[torch.Tensor, object], core(inputs))
            _sync(device)
            forward_samples.append(time.perf_counter() - start)
            state_values = _state_tensors(state)
            state_bytes = sum(
                t.numel() * t.element_size() for t in state_values
            )
            output_shape = tuple(output.shape)
            finite = finite and _finite((output, *state_values))
        input_gradient_finite = True
        for _ in range(repeats):
            values = inputs.detach().clone().requires_grad_(True)
            _sync(device)
            start = time.perf_counter()
            output, state = cast(tuple[torch.Tensor, object], core(values))
            output.float().square().mean().backward()
            _sync(device)
            backward_samples.append(time.perf_counter() - start)
            finite = finite and _finite((output, *_state_tensors(state)))
            input_gradient_finite = input_gradient_finite and (
                values.grad is not None and _finite((values.grad,))
            )
    peak_device = None
    if device.type == "cuda":
        peak_device = int(torch.cuda.max_memory_allocated(device))
    elif device.type == "xpu":
        peak_device = int(torch.xpu.max_memory_allocated(device))
    return {
        "output_shape": list(output_shape),
        "dtype": str(inputs.dtype),
        "forward_seconds": forward_samples,
        "forward_median_seconds": statistics.median(forward_samples),
        "forward_backward_seconds": backward_samples,
        "forward_backward_median_seconds": statistics.median(backward_samples),
        "final_state_bytes": state_bytes,
        "process_rss_start_bytes": rss.start_bytes,
        "process_rss_peak_bytes": rss.peak_bytes,
        "device_peak_allocated_bytes": peak_device,
        "finite": finite and input_gradient_finite,
        "input_gradient_finite": input_gradient_finite,
    }


def _shape_record(
    gap_id: str,
    core_name: str,
    device: torch.device,
    batch: int,
    length: int,
    width: int,
    seed: int,
    repeats: int,
) -> dict[str, object]:
    generator = torch.Generator(device="cpu").manual_seed(seed)
    inputs = (0.01 * torch.randn(batch, length, width, generator=generator)).to(
        device
    )
    core = _make_core(core_name, width, seed=seed).to(device)
    result = _timed_case(core, inputs, device, repeats)
    result.update(
        {
            "gap_id": gap_id,
            "core": core_name,
            "device": str(device),
            "batch_size": batch,
            "sequence_length": length,
            "path_dimension": width,
            "state_feature_width": core.feature_size,
            "trainable_parameter_count": sum(
                parameter.numel() for parameter in core.parameters()
            ),
            "buffer_bytes": sum(
                buffer.numel() * buffer.element_size()
                for buffer in core.buffers()
            ),
            "seed": seed,
            "status": "PASS" if result["finite"] else "FAIL",
        }
    )
    del core, inputs
    if device.type == "cuda":
        torch.cuda.empty_cache()
    elif device.type == "xpu":
        torch.xpu.empty_cache()
    return result


def run_c01(
    device: torch.device,
    core_filter: str | None = None,
) -> list[dict[str, object]]:
    selected = (core_filter,) if core_filter else CORE_NAMES
    return [
        _shape_record(
            "TG-C01",
            name,
            device,
            batch,
            32,
            3,
            20261207 + core_index * 101 + batch,
            3,
        )
        for core_index, name in enumerate(selected)
        for batch in (1, 4, 8, 16, 32)
    ]


def _model_width_case(
    variant: str, width: int, device: torch.device, seed: int
) -> dict[str, object]:
    batch, length = 1, 4
    if variant == "signature_d3":
        feature_width = sum(width**level for level in range(4))
    elif variant == "signature_d2":
        feature_width = sum(width**level for level in range(3))
    elif variant == "log_signature":
        feature_width = 1 + width + width * (width - 1) // 2
    elif variant == "e2":
        feature_width = 1 + width + width * (width - 1) // 2 + 16
    else:
        feature_width = 1 + width + width**2 + 16
    estimate = batch * length * feature_width * 4 * 4
    available, _ = _device_memory(device)
    if estimate > available // 4:
        return {
            "gap_id": "TG-C02",
            "variant": variant,
            "device": str(device),
            "path_dimension": width,
            "sequence_length": length,
            "feature_width": feature_width,
            "estimated_peak_activation_bytes": estimate,
            "available_memory_bytes": available,
            "status": "SKIP",
            "reason": "Predeclared allocation guard: estimated autograd "
            "activation exceeds 25% of available memory.",
        }

    if variant == "e4":
        generator = torch.Generator(device="cpu").manual_seed(seed)
        inputs = torch.randn(batch, length, width, generator=generator).to(
            device
        )
        core = _make_core("e4", width, seed=seed).to(device)
        return _core_width_case(core, inputs, variant, width, device, seed)

    depth = 3 if variant == "signature_d3" else 2
    config = KSKBLConfig(
        vocab_size=16,
        embedding_dim=width,
        signature_depth=depth,
        num_classes=2,
        append_clock=False,
    )
    if variant.startswith("signature"):
        model: nn.Module = KSKBLSequenceClassifier(config)
    elif variant == "log_signature":
        model = LogSignatureSequenceClassifier(config)
    else:
        model = SelectiveTensorSketchSequenceClassifier(
            config, sketch_dim=16, seed=seed
        )
    model = model.to(device)
    generator = torch.Generator(device="cpu").manual_seed(seed)
    tokens = torch.randint(0, 16, (batch, length), generator=generator).to(
        device
    )
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    parameter_bytes = sum(
        parameter.numel() * parameter.element_size()
        for parameter in model.parameters()
    )
    _reset_peak(device)
    with _RssSampler() as rss:
        _sync(device)
        start = time.perf_counter()
        logits = model(tokens)
        logits.float().square().mean().backward()
        _sync(device)
        elapsed = time.perf_counter() - start
        finite = _finite((logits,)) and all(
            parameter.grad is None or _finite((parameter.grad,))
            for parameter in model.parameters()
        )
    peak = None
    if device.type == "cuda":
        peak = int(torch.cuda.max_memory_allocated(device))
    elif device.type == "xpu":
        peak = int(torch.xpu.max_memory_allocated(device))
    return {
        "gap_id": "TG-C02",
        "variant": variant,
        "device": str(device),
        "path_dimension": width,
        "embedding_width": width,
        "sequence_length": length,
        "feature_width": feature_width,
        "output_shape": list(logits.shape),
        "trainable_parameter_count": parameter_count,
        "trainable_parameter_bytes": parameter_bytes,
        "estimated_peak_activation_bytes": estimate,
        "forward_backward_seconds": elapsed,
        "process_rss_start_bytes": rss.start_bytes,
        "process_rss_peak_bytes": rss.peak_bytes,
        "device_peak_allocated_bytes": peak,
        "seed": seed,
        "status": "PASS" if finite else "FAIL",
    }


def _core_width_case(
    core: nn.Module,
    inputs: torch.Tensor,
    variant: str,
    width: int,
    device: torch.device,
    seed: int,
) -> dict[str, object]:
    inputs = inputs.detach().requires_grad_(True)
    _reset_peak(device)
    with _RssSampler() as rss:
        _sync(device)
        start = time.perf_counter()
        output, state = cast(tuple[torch.Tensor, object], core(inputs))
        output.float().square().mean().backward()
        _sync(device)
        elapsed = time.perf_counter() - start
        finite = _finite(
            (output, cast(torch.Tensor, inputs.grad), *_state_tensors(state))
        )
    peak = None
    if device.type == "cuda":
        peak = int(torch.cuda.max_memory_allocated(device))
    elif device.type == "xpu":
        peak = int(torch.xpu.max_memory_allocated(device))
    return {
        "gap_id": "TG-C02",
        "variant": variant,
        "device": str(device),
        "path_dimension": width,
        "sequence_length": int(inputs.shape[1]),
        "feature_width": core.feature_size,
        "trainable_parameter_count": sum(
            parameter.numel() for parameter in core.parameters()
        ),
        "buffer_bytes": sum(
            buffer.numel() * buffer.element_size() for buffer in core.buffers()
        ),
        "forward_backward_seconds": elapsed,
        "process_rss_start_bytes": rss.start_bytes,
        "process_rss_peak_bytes": rss.peak_bytes,
        "device_peak_allocated_bytes": peak,
        "seed": seed,
        "status": "PASS" if finite else "FAIL",
    }


def run_c02(
    device: torch.device,
    core_filter: str | None = None,
) -> list[dict[str, object]]:
    variants = ("signature_d2", "signature_d3", "log_signature", "e2", "e4")
    selected = (core_filter,) if core_filter else variants
    return [
        _model_width_case(variant, width, device, 20261220 + width + index)
        for width in WIDTHS
        for index, variant in enumerate(selected)
    ]


def run_c03(
    device: torch.device,
    max_case_seconds: float = 30.0,
    core_filter: str | None = None,
    max_length: int = 65536,
) -> list[dict[str, object]]:
    if device.type == "cpu":
        torch.set_num_threads(1)
    records: list[dict[str, object]] = []
    selected = (core_filter,) if core_filter else CORE_NAMES
    for core_index, name in enumerate(selected):
        seconds_per_token: float | None = None
        for length in LENGTHS:
            if length > max_length:
                records.append(
                    {
                        "gap_id": "TG-C03",
                        "core": name,
                        "device": str(device),
                        "batch_size": 1,
                        "sequence_length": length,
                        "maximum_tested_length": max_length,
                        "status": "SKIP",
                        "reason": "Excluded by the explicit --max-length "
                        "bound for this run.",
                    }
                )
                print(
                    f"TG-C03 {name} N={length}: SKIP; "
                    f"--max-length={max_length}",
                    flush=True,
                )
                continue
            estimate = (
                None
                if seconds_per_token is None
                else seconds_per_token * length * 1.5
            )
            if estimate is not None and estimate > max_case_seconds:
                records.append(
                    {
                        "gap_id": "TG-C03",
                        "core": name,
                        "device": str(device),
                        "batch_size": 1,
                        "sequence_length": length,
                        "estimated_seconds": estimate,
                        "time_limit_seconds": max_case_seconds,
                        "status": "SKIP",
                        "reason": "Predeclared per-case runtime limit.",
                    }
                )
                print(
                    f"TG-C03 {name} N={length}: SKIP; "
                    f"estimated={estimate:.3f}s",
                    flush=True,
                )
                continue
            record = _shape_record(
                "TG-C03",
                name,
                device,
                1,
                length,
                3,
                20261300 + core_index * 101 + length,
                1,
            )
            records.append(record)
            print(
                f"TG-C03 {name} N={length}: {record['status']}",
                flush=True,
            )
            seconds = float(record["forward_median_seconds"]) + float(
                record["forward_backward_median_seconds"]
            )
            seconds_per_token = seconds / length
    return records


def _error(
    actual: torch.Tensor,
    reference: torch.Tensor,
    *,
    rtol: float = 5e-4,
) -> dict[str, object]:
    actual64 = actual.detach().double()
    reference64 = reference.detach().double()
    delta = (actual64 - reference64).abs()
    return {
        "max_absolute_error": float(delta.max().item()),
        "mean_absolute_error": float(delta.mean().item()),
        "within_tolerance": bool(
            torch.allclose(actual64, reference64, atol=1e-5, rtol=rtol)
        ),
    }


def run_c04() -> list[dict[str, object]]:
    torch.set_num_threads(1)
    records = []
    cases = [(scale, "random") for scale in (1e-4, 1.0, 100.0)]
    cases.extend(((1.0, "alternating"), (100.0, "alternating")))
    for core_index, name in enumerate(CORE_NAMES):
        for scale, pattern in cases:
            seed = 20261208 + core_index * 11 + int(scale * 10) + len(pattern)
            generator = torch.Generator(device="cpu").manual_seed(seed)
            base = torch.randn(1, 256, 3, generator=generator)
            if pattern == "alternating":
                signs = torch.where(
                    torch.arange(256) % 2 == 0, 1.0, -1.0
                ).reshape(1, 256, 1)
                base = base * signs
            values32 = (base * scale).requires_grad_(True)
            values64 = values32.detach().double().requires_grad_(True)
            core32 = _make_core(name, seed=seed)
            core64 = copy.deepcopy(core32).double()
            output32, state32 = cast(
                tuple[torch.Tensor, object], core32(values32)
            )
            output64, state64 = cast(
                tuple[torch.Tensor, object], core64(values64)
            )
            output32[:, -1].square().mean().backward()
            output64[:, -1].square().mean().backward()
            state32_values, state64_values = (
                _state_tensors(state32),
                _state_tensors(state64),
            )
            output_error = _error(output32, output64)
            gradient_error = _error(
                cast(torch.Tensor, values32.grad),
                cast(torch.Tensor, values64.grad),
                rtol=2e-3,
            )
            state_errors = [
                _error(a, b)
                for a, b in zip(state32_values, state64_values, strict=True)
            ]
            finite = _finite(
                (
                    output32,
                    output64,
                    cast(torch.Tensor, values32.grad),
                    cast(torch.Tensor, values64.grad),
                    *state32_values,
                    *state64_values,
                )
            )
            close = (
                output_error["within_tolerance"]
                and gradient_error["within_tolerance"]
                and all(item["within_tolerance"] for item in state_errors)
            )
            records.append(
                {
                    "gap_id": "TG-C04",
                    "core": name,
                    "device": "cpu",
                    "path_dimension": 3,
                    "sequence_length": 256,
                    "scale": scale,
                    "pattern": pattern,
                    "seed": seed,
                    "output_error": output_error,
                    "gradient_error": gradient_error,
                    "state_errors": state_errors,
                    "finite": finite,
                    "within_tolerance": close,
                    "status": "PASS" if finite and close else "FAIL",
                }
            )
    return records


def _chunked(
    core: nn.Module, inputs: torch.Tensor, partition: Sequence[int]
) -> tuple[torch.Tensor, object, bool]:
    state = core.init_state(
        inputs.shape[0], device=inputs.device, dtype=inputs.dtype
    )
    outputs: list[torch.Tensor] = []
    offset = 0
    nonzero_continuation_state = False
    for size in partition:
        chunk = inputs[:, offset : offset + size]
        if hasattr(core, "forward_chunk"):
            chunk_output, state = core.forward_chunk(chunk, state)
        else:
            steps = []
            for increment in chunk.unbind(dim=1):
                output, state = core.step(increment, state)
                steps.append(output)
            chunk_output = torch.stack(steps, dim=1)
        outputs.append(chunk_output)
        offset += size
        if len(outputs) == 1:
            if hasattr(state, "levels"):
                informative_state = state.levels[1:]
            elif hasattr(state, "level_zero"):
                informative_state = (
                    state.level_one,
                    state.level_two,
                    state.level_three_sketch,
                )
            else:
                informative_state = _state_tensors(state)
            nonzero_continuation_state = any(
                bool(torch.count_nonzero(tensor).item())
                for tensor in informative_state
            )
    if offset != inputs.shape[1]:
        raise ValueError("Partition did not cover all input increments.")
    return torch.cat(outputs, dim=1), state, nonzero_continuation_state


def run_c06(
    device: torch.device,
    core_filter: str | None = None,
) -> list[dict[str, object]]:
    records = []
    partitions = ((1, 11), (3, 4, 5), (5, 7))
    selected_cores = (core_filter,) if core_filter else CORE_NAMES
    for core_index, name in enumerate(selected_cores):
        seed = 20261212 + core_index
        generator = torch.Generator(device="cpu").manual_seed(seed)
        inputs_cpu = 0.2 * torch.randn(2, 12, 3, generator=generator)
        targets = torch.randn(2, 12, 4, generator=generator).to(device)
        core_base = _make_core(name, seed=seed).to(device)
        torch.manual_seed(seed + 1)
        readout_base = nn.Linear(core_base.feature_size, 4).to(device)
        full_core, full_readout = copy.deepcopy(core_base), copy.deepcopy(
            readout_base
        )
        full_inputs = inputs_cpu.to(device).requires_grad_(True)
        full_features, full_state = cast(
            tuple[torch.Tensor, object], full_core(full_inputs)
        )
        full_loss = (full_readout(full_features) - targets).square().mean()
        full_loss.backward()
        for partition in partitions:
            chunk_core, chunk_readout = copy.deepcopy(core_base), copy.deepcopy(
                readout_base
            )
            chunk_inputs = inputs_cpu.to(device).requires_grad_(True)
            chunk_features, chunk_state, continuation_nonzero = _chunked(
                chunk_core, chunk_inputs, partition
            )
            chunk_loss = (
                (chunk_readout(chunk_features) - targets).square().mean()
            )
            chunk_loss.backward()
            checks = {
                "features": _error(chunk_features, full_features),
                "input_gradient": _error(
                    cast(torch.Tensor, chunk_inputs.grad),
                    cast(torch.Tensor, full_inputs.grad),
                ),
                "readout_weight_gradient": _error(
                    cast(torch.Tensor, chunk_readout.weight.grad),
                    cast(torch.Tensor, full_readout.weight.grad),
                ),
                "readout_bias_gradient": _error(
                    cast(torch.Tensor, chunk_readout.bias.grad),
                    cast(torch.Tensor, full_readout.bias.grad),
                ),
            }
            state_errors = [
                _error(a, b)
                for a, b in zip(
                    _state_tensors(chunk_state),
                    _state_tensors(full_state),
                    strict=True,
                )
            ]
            close = continuation_nonzero and all(
                item["within_tolerance"]
                for item in (*checks.values(), *state_errors)
            )
            finite = _finite(
                (
                    full_features,
                    chunk_features,
                    cast(torch.Tensor, full_inputs.grad),
                    cast(torch.Tensor, chunk_inputs.grad),
                    cast(torch.Tensor, full_readout.weight.grad),
                    cast(torch.Tensor, chunk_readout.weight.grad),
                    *_state_tensors(full_state),
                    *_state_tensors(chunk_state),
                )
            )
            records.append(
                {
                    "gap_id": "TG-C06",
                    "core": name,
                    "device": str(device),
                    "partition": list(partition),
                    "dtype": "torch.float32",
                    "seed": seed,
                    "nonzero_continuation_state": continuation_nonzero,
                    "core_trainable_parameter_count": sum(
                        parameter.numel()
                        for parameter in core_base.parameters()
                    ),
                    "core_parameter_gradient_status": "NOT_APPLICABLE",
                    "readout_gradient_errors": checks,
                    "state_max_absolute_error": max(
                        item["max_absolute_error"] for item in state_errors
                    ),
                    "finite": finite,
                    "within_tolerance": close,
                    "status": "PASS" if finite and close else "FAIL",
                }
            )
        del core_base, full_core, full_readout
        if device.type == "cuda":
            torch.cuda.empty_cache()
        elif device.type == "xpu":
            torch.xpu.empty_cache()
    return records


def _run(
    gap: str,
    device: torch.device,
    core_filter: str | None = None,
    max_length: int = 65536,
) -> list[dict[str, object]]:
    if gap == "TG-C01":
        return run_c01(device, core_filter)
    if gap == "TG-C02":
        return run_c02(device, core_filter)
    if gap == "TG-C03":
        return run_c03(device, core_filter=core_filter, max_length=max_length)
    if gap == "TG-C04":
        return run_c04()
    if gap == "TG-C06":
        return run_c06(device, core_filter)
    raise ValueError(f"Unsupported validation gap: {gap}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--gap",
        required=True,
        choices=("TG-C01", "TG-C02", "TG-C03", "TG-C04", "TG-C06"),
    )
    parser.add_argument(
        "--device", choices=("cpu", "cuda", "xpu"), default="cpu"
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--core",
        choices=(*CORE_NAMES, "signature_d2", "signature_d3"),
    )
    parser.add_argument(
        "--max-length", type=int, choices=LENGTHS, default=65536
    )
    args = parser.parse_args()
    device = torch.device(args.device)
    _validate_device(device)
    commit, dirty = git_metadata()
    try:
        records = _run(args.gap, device, args.core, args.max_length)
    except Exception as error:
        records = [
            {
                "gap_id": args.gap,
                "device": str(device),
                "status": "FAIL",
                "exception": repr(error),
                "traceback": traceback.format_exc(),
            }
        ]
    statuses = {str(record.get("status")) for record in records}
    overall = (
        "FAIL"
        if "FAIL" in statuses
        else ("SKIP" if "SKIP" in statuses else "PASS")
    )
    result: dict[str, object] = {
        "experiment": f"test_gap_validation_{args.gap.lower()}",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "test_id": args.gap,
        "status": overall,
        "git_commit": commit,
        "working_tree_dirty": dirty,
        "command": (
            f'"{sys.executable}" -m benchmarks.validate_test_gaps '
            + " ".join(sys.argv[1:])
        ),
        "hardware": _metadata(device),
        "protocol": {
            "path": PROTOCOLS[args.gap],
            "compiler": "eager",
            "dtype": "float32 unless the protocol specifies otherwise",
            "seed_base": 20261207,
            "accelerator_synchronization": True,
        },
        "source_sha256": source_hashes(SOURCE_PATHS),
        "records": records,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))
    if overall == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
