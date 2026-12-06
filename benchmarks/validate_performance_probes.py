"""Run compiled-execution and profiler probes for TG-P01 and TG-P02."""

from __future__ import annotations

import argparse
import json
import platform
import statistics
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore

CORE_NAMES = ("signature", "log_signature", "e2", "e4")
SOURCE_PATHS = (
    Path("benchmarks/validate_performance_probes.py"),
    Path("kskbl/core.py"),
    Path("kskbl/logsignature.py"),
    Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
)


def _make_core(name: str) -> torch.nn.Module:
    if name == "signature":
        return TruncatedSignatureCore(path_dim=3, depth=3)
    if name == "log_signature":
        return LogSignatureCore(path_dim=3)
    if name == "e2":
        return SelectiveTensorSketchCore(path_dim=3, sketch_dim=16, seed=7)
    return RecursiveSignature3TensorSketch(path_dim=3, sketch_dim=16, seed=7)


def _sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elif device.type == "xpu":
        torch.xpu.synchronize(device)


def _environment(device: torch.device) -> dict[str, object]:
    result: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "python": sys.version,
        "torch": torch.__version__,
        "numpy": numpy.__version__,
        "device": str(device),
        "cuda_available": torch.cuda.is_available(),
        "cuda_runtime": torch.version.cuda,
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    if device.type == "cuda":
        props = torch.cuda.get_device_properties(device)
        result["device_name"] = props.name
        result["device_memory_bytes"] = props.total_memory
    elif device.type == "xpu":
        props = torch.xpu.get_device_properties(device)
        result["device_name"] = props.name
        result["device_memory_bytes"] = getattr(props, "total_memory", None)
    return result


def _base_record(test_id: str, device: torch.device) -> dict[str, object]:
    return {
        "test_id": test_id,
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git": git_metadata(),
        "environment": _environment(device),
        "source_hashes": source_hashes(SOURCE_PATHS),
        "seed": 20261214,
        "protocol": f"research/protocols/{test_id}_PERFORMANCE.md",
    }


def _compile_probe(device: torch.device) -> dict[str, object]:
    record = _base_record("TG-P01", device)
    generator = torch.Generator(device="cpu").manual_seed(20261214)
    inputs = torch.randn(1, 8, 3, generator=generator).to(device)
    eager = TruncatedSignatureCore(path_dim=3, depth=2).to(device)
    record["command"] = (
        f'"{sys.executable}" -m benchmarks.validate_performance_probes '
        f"--device {device.type} --probe compile"
    )
    try:
        eager_output, _ = eager(inputs)
        _sync(device)
        compiled = torch.compile(eager, fullgraph=False, dynamic=False)
        compile_start = time.perf_counter()
        compiled_output, _ = compiled(inputs)
        _sync(device)
        first_call_seconds = time.perf_counter() - compile_start
        samples = []
        for _ in range(3):
            _sync(device)
            start = time.perf_counter()
            compiled_output, _ = compiled(inputs)
            _sync(device)
            samples.append(time.perf_counter() - start)
        torch.testing.assert_close(compiled_output, eager_output)
        record.update(
            {
                "status": "PASS",
                "backend": "default torch.compile backend (Inductor)",
                "first_compile_and_run_seconds": first_call_seconds,
                "steady_state_seconds": samples,
                "steady_state_median_seconds": statistics.median(samples),
                "eager_vs_compiled_close": True,
            }
        )
    except Exception as error:
        message = str(error)
        missing_toolchain = any(
            token in (type(error).__name__ + " " + message).lower()
            for token in (
                "tritonmissing",
                "triton is not installed",
                "inductor is not supported",
            )
        )
        record.update(
            {
                "status": "BLOCKED" if missing_toolchain else "FAIL",
                "exception_type": type(error).__name__,
                "exception_message": message,
                "traceback": traceback.format_exc(),
            }
        )
    return record


def _profiler_probe(device: torch.device) -> dict[str, object]:
    record = _base_record("TG-P02", device)
    record["command"] = (
        f'"{sys.executable}" -m benchmarks.validate_performance_probes '
        f"--device {device.type} --probe profiler"
    )
    activities = [torch.profiler.ProfilerActivity.CPU]
    if device.type == "cuda":
        activities.append(torch.profiler.ProfilerActivity.CUDA)
    if device.type == "xpu":
        activities.append(torch.profiler.ProfilerActivity.XPU)
    per_core = []
    try:
        for index, name in enumerate(CORE_NAMES):
            generator = torch.Generator(device="cpu").manual_seed(
                20261214 + index
            )
            inputs = (0.01 * torch.randn(1, 8, 3, generator=generator)).to(
                device
            )
            core = _make_core(name).to(device)
            inputs.requires_grad_(True)
            if device.type == "cuda":
                torch.cuda.reset_peak_memory_stats(device)
            elif device.type == "xpu":
                torch.xpu.reset_peak_memory_stats(device)
            with torch.profiler.profile(
                activities=activities,
                record_shapes=True,
                profile_memory=True,
                with_flops=True,
            ) as profiler:
                output, _ = core(inputs)
                output.float().square().mean().backward()
                _sync(device)
            events = profiler.key_averages(group_by_input_shape=True)
            rows = []
            for event in events:
                flop_count = getattr(event, "flops", None)
                rows.append(
                    {
                        "operator": event.key,
                        "count": event.count,
                        "input_shapes": event.input_shapes,
                        "self_cpu_time_total_us": event.self_cpu_time_total,
                        "self_device_time_total_us": getattr(
                            event, "self_device_time_total", None
                        ),
                        "reported_flops": flop_count,
                        "self_cpu_memory_usage_bytes": event.self_cpu_memory_usage,
                    }
                )
            reported_flops = sum(
                int(row["reported_flops"] or 0) for row in rows
            )
            per_core.append(
                {
                    "core": name,
                    "shape": list(inputs.shape),
                    "dtype": str(inputs.dtype),
                    "finite_output": bool(torch.isfinite(output).all().item()),
                    "finite_input_gradient": bool(
                        inputs.grad is not None
                        and torch.isfinite(inputs.grad).all().item()
                    ),
                    "peak_device_allocated_bytes": (
                        int(torch.cuda.max_memory_allocated(device))
                        if device.type == "cuda"
                        else (
                            int(torch.xpu.max_memory_allocated(device))
                            if device.type == "xpu"
                            else None
                        )
                    ),
                    "reported_profiler_flops": reported_flops,
                    "operator_events": rows,
                }
            )
        record.update(
            {
                "status": "PASS",
                "method": "torch.profiler with CPU activity and accelerator activity when selected, record_shapes=True, profile_memory=True, with_flops=True; B=1,L=8,path_dim=3, forward+backward.",
                "interpretation_limit": "Profiler FLOPs cover only operators for which this PyTorch version implements a FLOP estimator. A zero or low count is not a complete algorithmic FLOP count; inspect operator events and shapes.",
                "cores": per_core,
            }
        )
    except Exception as error:
        record.update(
            {
                "status": "FAIL",
                "exception_type": type(error).__name__,
                "exception_message": str(error),
                "traceback": traceback.format_exc(),
                "cores_completed": [row["core"] for row in per_core],
            }
        )
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--device", required=True, choices=("cpu", "cuda", "xpu")
    )
    parser.add_argument(
        "--probe", required=True, choices=("compile", "profiler")
    )
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable.")
    if device.type == "xpu" and not torch.xpu.is_available():
        raise RuntimeError("XPU is unavailable.")
    result = (
        _compile_probe(device)
        if args.probe == "compile"
        else _profiler_probe(device)
    )
    result["output_path"] = str(args.output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "test_id": result["test_id"],
                "status": result["status"],
                "output": str(args.output),
            }
        )
    )


if __name__ == "__main__":
    main()
