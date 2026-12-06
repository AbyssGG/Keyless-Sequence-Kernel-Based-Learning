"""Measure eager sequence-core latency and accelerator memory use."""

from __future__ import annotations

import argparse
import json
import math
import os
import platform
import statistics
import sys
import time
from dataclasses import dataclass, fields, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence, cast

import torch
from torch import nn

from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from experiments.synthetic.run_artifacts import (
    git_metadata,
    source_hashes,
    write_json,
)
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore

CORE_NAMES = ("signature", "log_signature", "e2", "e4")
DEFAULT_BATCH_SIZES = (1, 4)
DEFAULT_SEQUENCE_LENGTHS = (32, 128, 512)


@dataclass(frozen=True)
class BenchmarkConfig:
    """Inputs that define one reproducible core benchmark run."""

    device: torch.device
    batch_sizes: tuple[int, ...]
    sequence_lengths: tuple[int, ...]
    warmup_runs: int
    repeats: int
    core_names: tuple[str, ...]
    seed: int


def _create_core(core_name: str) -> nn.Module:
    """Create a fixed-size core for a sequence-interaction benchmark."""
    if core_name == "signature":
        return TruncatedSignatureCore(path_dim=3, depth=3)
    if core_name == "log_signature":
        return LogSignatureCore(path_dim=3)
    if core_name == "e2":
        return SelectiveTensorSketchCore(
            path_dim=3,
            sketch_dim=16,
            seed=7,
        )
    if core_name == "e4":
        return RecursiveSignature3TensorSketch(
            path_dim=3,
            sketch_dim=16,
            seed=7,
        )
    raise ValueError(f"Unknown core: {core_name}")


def _synchronize(device: torch.device) -> None:
    """Wait for queued work on an accelerator device."""
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elif device.type == "xpu":
        torch.xpu.synchronize(device)


def _state_tensors(value: object) -> tuple[torch.Tensor, ...]:
    """Collect tensors recursively from dataclass or tuple state containers."""
    if isinstance(value, torch.Tensor):
        return (value,)
    if isinstance(value, (tuple, list)):
        return tuple(
            tensor for item in value for tensor in _state_tensors(item)
        )
    if is_dataclass(value) and not isinstance(value, type):
        return tuple(
            tensor
            for field in fields(value)
            for tensor in _state_tensors(getattr(value, field.name))
        )
    return ()


def _percentile95(values: Sequence[float]) -> float:
    """Return the nearest-rank 95th percentile."""
    return sorted(values)[math.ceil(0.95 * len(values)) - 1]


def _measure(
    core: nn.Module,
    inputs: torch.Tensor,
    *,
    backward: bool,
    config: BenchmarkConfig,
) -> dict[str, object]:
    """Measure one core mode and report memory high-water marks."""
    device = config.device

    def run_once() -> torch.Tensor:
        if backward:
            values = inputs.detach().clone().requires_grad_(True)
            features, _ = cast(
                tuple[torch.Tensor, object],
                core(values),
            )
            features.float().square().mean().backward()
            return features
        with torch.inference_mode():
            features, _ = cast(
                tuple[torch.Tensor, object],
                core(inputs),
            )
        return features

    for _ in range(config.warmup_runs):
        run_once()
    _synchronize(device)

    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)
        baseline_bytes = torch.cuda.memory_allocated(device)
    elif device.type == "xpu":
        torch.xpu.reset_peak_memory_stats(device)
        baseline_bytes = torch.xpu.memory_allocated(device)
    else:
        baseline_bytes = 0

    samples_ms = []
    for _ in range(config.repeats):
        _synchronize(device)
        start_time = time.perf_counter()
        run_once()
        _synchronize(device)
        samples_ms.append((time.perf_counter() - start_time) * 1000.0)

    peak_bytes = None
    peak_increment_bytes = None
    if device.type == "cuda":
        peak_bytes = torch.cuda.max_memory_allocated(device)
        peak_increment_bytes = peak_bytes - baseline_bytes
    elif device.type == "xpu":
        peak_bytes = torch.xpu.max_memory_allocated(device)
        peak_increment_bytes = peak_bytes - baseline_bytes

    median_ms = statistics.median(samples_ms)
    tokens = inputs.shape[0] * inputs.shape[1]
    return {
        "mode": "forward_backward" if backward else "forward",
        "warmup_runs": config.warmup_runs,
        "repeats": config.repeats,
        "median_ms": median_ms,
        "p95_ms": _percentile95(samples_ms),
        "minimum_ms": min(samples_ms),
        "maximum_ms": max(samples_ms),
        "sequences_per_second": inputs.shape[0] / (median_ms / 1000.0),
        "valid_tokens_per_second": tokens / (median_ms / 1000.0),
        "samples_ms": samples_ms,
        "baseline_allocated_bytes": baseline_bytes,
        "peak_allocated_bytes": peak_bytes,
        "peak_increment_bytes": peak_increment_bytes,
    }


def _hardware_metadata(device: torch.device) -> dict[str, object]:
    """Collect host and selected-device metadata."""
    metadata: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "logical_cpu_count": os.cpu_count(),
        "device": str(device),
        "torch_version": torch.__version__,
        "python_version": sys.version.split()[0],
    }
    if device.type == "cuda":
        cuda_properties = torch.cuda.get_device_properties(device)
        metadata.update(
            {
                "device_name": cuda_properties.name,
                "device_total_memory_bytes": cuda_properties.total_memory,
                "compute_capability": list(
                    torch.cuda.get_device_capability(device)
                ),
                "cuda_runtime": torch.version.cuda,
            }
        )
    elif device.type == "xpu":
        xpu_properties = torch.xpu.get_device_properties(device)
        metadata.update(
            {
                "device_name": xpu_properties.name,
                "device_total_memory_bytes": getattr(
                    xpu_properties, "total_memory", None
                ),
            }
        )
    return metadata


def _benchmark_condition(
    core_name: str,
    batch_size: int,
    sequence_length: int,
    config: BenchmarkConfig,
) -> dict[str, object]:
    """Measure one core, batch, and sequence-length condition."""
    generator = torch.Generator(device="cpu").manual_seed(config.seed)
    inputs = (
        0.01
        * torch.randn(
            batch_size,
            sequence_length,
            3,
            generator=generator,
        )
    ).to(config.device)
    core = _create_core(core_name).to(config.device)
    with torch.inference_mode():
        _, state = cast(
            tuple[torch.Tensor, object],
            core(inputs),
        )
    state_bytes = sum(
        tensor.numel() * tensor.element_size()
        for tensor in _state_tensors(state)
    )
    buffer_bytes = sum(
        buffer.numel() * buffer.element_size() for buffer in core.buffers()
    )
    parameter_count = sum(parameter.numel() for parameter in core.parameters())
    record = {
        "core": core_name,
        "path_dimension": 3,
        "state_feature_width": core.feature_size,
        "batch_size": batch_size,
        "sequence_length": sequence_length,
        "dtype": str(inputs.dtype),
        "parameter_count": parameter_count,
        "parameter_bytes": sum(
            parameter.numel() * parameter.element_size()
            for parameter in core.parameters()
        ),
        "buffer_bytes": buffer_bytes,
        "final_state_bytes": state_bytes,
        "forward": _measure(
            core,
            inputs,
            backward=False,
            config=config,
        ),
        "forward_backward": _measure(
            core,
            inputs,
            backward=True,
            config=config,
        ),
    }
    del core, inputs, state
    if config.device.type == "cuda":
        torch.cuda.empty_cache()
    elif config.device.type == "xpu":
        torch.xpu.empty_cache()
    return record


def run_benchmark(config: BenchmarkConfig) -> dict[str, object]:
    """Run core-level forward and forward/backward measurements."""
    device = config.device
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available.")
    if device.type == "xpu" and not torch.xpu.is_available():
        raise RuntimeError("Intel XPU is not available.")
    if config.warmup_runs < 0 or config.repeats < 2:
        raise ValueError("Use nonnegative warmups and at least two repeats.")

    source_paths = (
        Path(__file__),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
    )
    revision, dirty = git_metadata()
    records: list[dict[str, object]] = []
    for core_name in config.core_names:
        for batch_size in config.batch_sizes:
            for sequence_length in config.sequence_lengths:
                records.append(
                    _benchmark_condition(
                        core_name,
                        batch_size,
                        sequence_length,
                        config,
                    )
                )

    return {
        "experiment": "sequence_core_device_performance",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": revision,
        "working_tree_dirty": dirty,
        "source_sha256": source_hashes(source_paths),
        "hardware": _hardware_metadata(device),
        "protocol": {
            "compiler": "eager",
            "warmup_runs": config.warmup_runs,
            "measurement_repeats": config.repeats,
            "statistics": ["median", "nearest-rank p95", "min", "max"],
            "sync_before_and_after_each_sample": device.type != "cpu",
            "scope": "feature-core forward and forward/backward only",
            "seeds": [config.seed],
        },
        "limitations": [
            "These are core-only measurements, not complete model results.",
            "No FLOP count, energy, compilation, decode, prefill, or TTFT "
            "measurement is included.",
            "The compared cores expose different feature maps and are not "
            "quality-matched baselines.",
        ],
        "records": records,
    }


def main() -> None:
    """Parse benchmark options and write the raw JSON record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--device", default="cuda", choices=("cpu", "cuda", "xpu")
    )
    parser.add_argument(
        "--batches", type=int, nargs="+", default=DEFAULT_BATCH_SIZES
    )
    parser.add_argument(
        "--lengths", type=int, nargs="+", default=DEFAULT_SEQUENCE_LENGTHS
    )
    parser.add_argument("--cores", nargs="+", default=CORE_NAMES)
    parser.add_argument("--warmup", type=int, default=3)
    parser.add_argument("--repeats", type=int, default=15)
    parser.add_argument("--seed", type=int, default=20261236)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/sequence_core_device_performance.json"),
    )
    args = parser.parse_args()
    result = run_benchmark(
        BenchmarkConfig(
            device=torch.device(args.device),
            batch_sizes=tuple(args.batches),
            sequence_lengths=tuple(args.lengths),
            warmup_runs=args.warmup,
            repeats=args.repeats,
            core_names=tuple(args.cores),
            seed=args.seed,
        )
    )
    write_json(args.output, result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
