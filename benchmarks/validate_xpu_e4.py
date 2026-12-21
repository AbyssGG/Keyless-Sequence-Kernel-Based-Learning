"""Run the focused Intel XPU E4 CPU-parity probe for TG-H03."""

from __future__ import annotations

import json
import platform
import sys
import traceback
from dataclasses import fields, is_dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)

SOURCE_PATHS = (
    Path("benchmarks/validate_xpu_e4.py"),
    Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
)


def _state_tensors(value: object) -> tuple[torch.Tensor, ...]:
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


def _error(actual: torch.Tensor, expected: torch.Tensor) -> float:
    torch.testing.assert_close(actual, expected, rtol=3e-4, atol=3e-5)
    return float((actual - expected).abs().max().item())


def main() -> None:
    output_path = Path(sys.argv[1])
    seed = 20261213
    generator = torch.Generator(device="cpu").manual_seed(seed)
    cpu_inputs = torch.randn(1, 8, 3, generator=generator)
    cpu_core = RecursiveSignature3TensorSketch(
        path_dim=3, sketch_dim=16, seed=7
    )
    xpu_core = RecursiveSignature3TensorSketch(
        path_dim=3, sketch_dim=16, seed=7
    ).to("xpu")
    cpu_inputs.requires_grad_(True)
    xpu_inputs = cpu_inputs.detach().to("xpu").requires_grad_(True)
    record: dict[str, object] = {
        "gap_id": "TG-H03",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "command": "python -m benchmarks.validate_xpu_e4 " + str(output_path),
        "git": git_metadata(),
        "protocol": "research/protocols/TG-H01-H06_XPU.md",
        "source_hashes": source_hashes(SOURCE_PATHS),
        "seed": seed,
        "shape": list(cpu_inputs.shape),
        "environment": {
            "platform": platform.platform(),
            "python": sys.version,
            "torch": torch.__version__,
            "numpy": numpy.__version__,
            "xpu_name": torch.xpu.get_device_properties(0).name,
            "xpu_memory_bytes": getattr(
                torch.xpu.get_device_properties(0), "total_memory", None
            ),
        },
    }
    try:
        cpu_features, cpu_state = cpu_core(cpu_inputs)
        xpu_features, xpu_state = xpu_core(xpu_inputs)
        cpu_features.square().mean().backward()
        xpu_features.square().mean().backward()
        torch.xpu.synchronize()
        feature_error = _error(xpu_features.cpu(), cpu_features.detach())
        state_errors = [
            _error(actual.cpu(), expected.detach())
            for actual, expected in zip(
                _state_tensors(xpu_state),
                _state_tensors(cpu_state),
                strict=True,
            )
        ]
        if cpu_inputs.grad is None or xpu_inputs.grad is None:
            raise AssertionError("Input gradient is missing.")
        gradient_error = _error(xpu_inputs.grad.cpu(), cpu_inputs.grad)

        chunk_outputs: list[torch.Tensor] = []
        state = xpu_core.init_state(1, device="xpu")
        first_output, state = xpu_core.forward_chunk(
            xpu_inputs.detach()[:, :3], state
        )
        chunk_outputs.append(first_output)
        nonzero_continuation = any(
            bool(torch.count_nonzero(value).item())
            for value in _state_tensors(state)[1:]
        )
        second_output, state = xpu_core.forward_chunk(
            xpu_inputs.detach()[:, 3:], state
        )
        chunk_outputs.append(second_output)
        torch.xpu.synchronize()
        chunk_error = _error(
            torch.cat(chunk_outputs, dim=1), xpu_features.detach()
        )
        final_state_errors = [
            _error(actual, expected.detach())
            for actual, expected in zip(
                _state_tensors(state), _state_tensors(xpu_state), strict=True
            )
        ]
        finite = all(
            bool(torch.isfinite(tensor).all().item())
            for tensor in (
                xpu_features,
                *(_state_tensors(xpu_state)),
                xpu_inputs.grad,
            )
        )
        passed = finite and nonzero_continuation
        record.update(
            {
                "status": "PASS" if passed else "FAIL",
                "finite": finite,
                "nonzero_continuation_state": nonzero_continuation,
                "max_feature_absolute_error": feature_error,
                "max_state_absolute_errors": state_errors,
                "max_input_gradient_absolute_error": gradient_error,
                "max_chunk_feature_absolute_error": chunk_error,
                "max_chunk_final_state_absolute_errors": final_state_errors,
                "tolerances": {"rtol": 3e-4, "atol": 3e-5},
            }
        )
    except Exception as error:
        record.update(
            {
                "status": "FAIL",
                "exception_type": type(error).__name__,
                "exception_message": str(error),
                "traceback": traceback.format_exc(),
            }
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "gap_id": "TG-H03",
                "status": record["status"],
                "output": str(output_path),
            }
        )
    )


if __name__ == "__main__":
    if not torch.xpu.is_available():
        raise RuntimeError("Intel XPU is unavailable.")
    main()
