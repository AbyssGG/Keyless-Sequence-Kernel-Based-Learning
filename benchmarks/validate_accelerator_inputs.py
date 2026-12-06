"""Validate accelerator input, mask, and state contracts for TG-C07."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import traceback
from dataclasses import fields, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

import numpy
import torch
from torch import nn

from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from kskbl.config import KSKBLConfig
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore
from kskbl.model import (
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)

CORE_NAMES = ("signature", "log_signature", "e2", "e4")
MODEL_NAMES = ("signature", "log_signature", "e2")
SOURCE_PATHS = (
    Path("benchmarks/validate_accelerator_inputs.py"),
    Path("kskbl/config.py"),
    Path("kskbl/core.py"),
    Path("kskbl/logsignature.py"),
    Path("kskbl/model.py"),
    Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
)


def _make_core(name: str) -> nn.Module:
    if name == "signature":
        return TruncatedSignatureCore(path_dim=3, depth=3)
    if name == "log_signature":
        return LogSignatureCore(path_dim=3)
    if name == "e2":
        return SelectiveTensorSketchCore(path_dim=3, sketch_dim=16, seed=7)
    if name == "e4":
        return RecursiveSignature3TensorSketch(
            path_dim=3, sketch_dim=16, seed=7
        )
    raise ValueError(f"Unknown core: {name}")


def _make_model(name: str) -> nn.Module:
    config = KSKBLConfig(
        vocab_size=8,
        embedding_dim=3,
        signature_depth=2,
        num_classes=2,
        padding_idx=0,
    )
    if name == "signature":
        return KSKBLSequenceClassifier(config)
    if name == "log_signature":
        return LogSignatureSequenceClassifier(config)
    if name == "e2":
        return SelectiveTensorSketchSequenceClassifier(
            config, sketch_dim=8, seed=7
        )
    raise ValueError(f"Unknown model: {name}")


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


def _record_check(
    name: str,
    function: Callable[[], object],
    expected: tuple[type[BaseException], ...] = (),
) -> dict[str, object]:
    try:
        value = function()
    except Exception as error:  # Record the exact backend exception.
        passed = bool(expected) and isinstance(error, expected)
        return {
            "check": name,
            "status": "PASS" if passed else "FAIL",
            "exception_type": type(error).__name__,
            "exception_message": str(error),
            "expected_exception_types": [item.__name__ for item in expected],
        }
    return {
        "check": name,
        "status": "FAIL" if expected else "PASS",
        "unexpected_success": bool(expected),
        "value_summary": str(value)[:300] if expected else None,
    }


def _core_case(
    name: str, device: torch.device, invalid_only: bool
) -> dict[str, object]:
    torch.manual_seed(20261213)
    core = _make_core(name).to(device)
    inputs = torch.randn(2, 2, 3, device=device)
    valid_mask = torch.tensor(
        [[True, False], [False, True]],
        dtype=torch.bool,
        device=device,
    )
    records = [
        _record_check(
            "invalid_rank",
            lambda: core(torch.randn(1, 3, device=device)),
            (ValueError,),
        ),
        _record_check(
            "invalid_width",
            lambda: core(torch.randn(1, 3, 2, device=device)),
            (ValueError,),
        ),
        _record_check(
            "integer_increments",
            lambda: core(torch.ones(1, 3, 3, device=device, dtype=torch.long)),
            (ValueError,),
        ),
        _record_check(
            "mask_wrong_shape",
            lambda: core(
                inputs, mask=torch.ones(2, 1, device=device, dtype=torch.bool)
            ),
            (ValueError,),
        ),
        _record_check(
            "mask_wrong_dtype",
            lambda: core(inputs, mask=torch.ones(2, 2, device=device)),
            (ValueError,),
        ),
        _record_check(
            "mask_wrong_device",
            lambda: core(
                inputs, mask=torch.empty(2, 2, dtype=torch.bool, device="meta")
            ),
            (ValueError,),
        ),
        _record_check(
            "state_wrong_batch",
            lambda: core(inputs, state=core.init_state(1, device=device)),
            (ValueError,),
        ),
        _record_check(
            "state_wrong_device",
            lambda: core(inputs, state=core.init_state(2, device="meta")),
            (ValueError,),
        ),
        _record_check(
            "state_wrong_dtype",
            lambda: core(
                inputs,
                state=core.init_state(2, device=device, dtype=torch.float64),
            ),
            (ValueError,),
        ),
        _record_check(
            "empty_batch",
            lambda: core(torch.empty(0, 4, 3, device=device)),
            (ValueError,),
        ),
    ]

    if not invalid_only:
        try:
            masked_features, masked_state = core(inputs, mask=valid_mask)
            compact_feature_errors = []
            compact_state_errors = []
            for batch_index in range(inputs.shape[0]):
                compact = inputs[
                    batch_index, valid_mask[batch_index]
                ].unsqueeze(0)
                compact_features, compact_state = core(compact)
                compact_feature_errors.append(
                    float(
                        (
                            masked_features[
                                batch_index, valid_mask[batch_index]
                            ]
                            - compact_features[0]
                        )
                        .abs()
                        .max()
                        .item()
                    )
                )
                compact_tensors = _state_tensors(compact_state)
                masked_tensors = tuple(
                    tensor[batch_index : batch_index + 1]
                    for tensor in _state_tensors(masked_state)
                )
                compact_state_errors.extend(
                    float((actual - expected).abs().max().item())
                    for actual, expected in zip(
                        masked_tensors, compact_tensors, strict=True
                    )
                )
            torch.testing.assert_close(
                torch.tensor(compact_feature_errors),
                torch.zeros(len(compact_feature_errors)),
                rtol=5e-4,
                atol=5e-5,
            )
            torch.testing.assert_close(
                torch.tensor(compact_state_errors),
                torch.zeros(len(compact_state_errors)),
                rtol=5e-4,
                atol=5e-5,
            )
            records.append(
                {
                    "check": "valid_mask_matches_compact_sequences",
                    "status": "PASS",
                    "max_feature_absolute_error": max(
                        compact_feature_errors, default=0.0
                    ),
                    "max_state_absolute_error": max(
                        compact_state_errors, default=0.0
                    ),
                }
            )
            state_before = tuple(
                t.detach().clone() for t in _state_tensors(masked_state)
            )
            empty_features, empty_state = core(
                inputs[:, :0], state=masked_state
            )
            torch.testing.assert_close(
                empty_features, inputs.new_empty(2, 0, core.feature_size)
            )
            empty_errors = [
                float((actual - expected).abs().max().item())
                for actual, expected in zip(
                    _state_tensors(empty_state), state_before, strict=True
                )
            ]
            records.append(
                {
                    "check": "empty_chunk_preserves_state",
                    "status": "PASS"
                    if max(empty_errors, default=0.0) == 0.0
                    else "FAIL",
                    "max_state_absolute_error": max(empty_errors, default=0.0),
                }
            )
        except Exception as error:
            records.append(
                {
                    "check": "valid_mask_and_empty_chunk",
                    "status": "FAIL",
                    "exception_type": type(error).__name__,
                    "exception_message": str(error),
                    "traceback": traceback.format_exc(),
                }
            )
    else:
        records.append(
            {
                "check": "valid_mask_matches_compact_sequences",
                "status": "BLOCKED",
                "reason": "Skipped by --invalid-only after repeated bounded valid-path timeout; see linked H01/H02 records.",
            }
        )

    statuses = {str(record["status"]) for record in records}
    overall = (
        "FAIL"
        if "FAIL" in statuses
        else "BLOCKED"
        if "BLOCKED" in statuses
        else "PASS"
    )
    return {"name": name, "status": overall, "checks": records}


def _model_case(name: str, device: torch.device) -> dict[str, object]:
    torch.manual_seed(20261213)
    model = _make_model(name).to(device)
    tokens = torch.tensor([[1, 3, 2, 0, 0], [2, 4, 5, 1, 0]], device=device)
    lengths = torch.tensor([3, 4], device=device)
    records = []
    try:
        logits = model(tokens, lengths)
        logits.square().mean().backward()
        torch.testing.assert_close(
            logits[0], model(tokens[:1, :3])[0], rtol=5e-4, atol=5e-5
        )
        torch.testing.assert_close(
            logits[1], model(tokens[1:2, :4])[0], rtol=5e-4, atol=5e-5
        )
        if not all(
            parameter.grad is None
            or bool(torch.isfinite(parameter.grad).all().item())
            for parameter in model.parameters()
        ):
            raise AssertionError("Non-finite model parameter gradient.")
        records.append(
            {"check": "forward_backward_right_padding", "status": "PASS"}
        )

        fresh = _make_model(name).to(device)
        fresh.load_state_dict(model.state_dict())
        torch.testing.assert_close(
            fresh(tokens, lengths), logits.detach(), rtol=5e-4, atol=5e-5
        )
        records.append({"check": "state_dict_round_trip", "status": "PASS"})
        bad_cases = [
            ("invalid_rank", lambda: model(tokens[0], lengths[:1])),
            ("invalid_length_shape", lambda: model(tokens, lengths[:1])),
            (
                "zero_length",
                lambda: model(tokens, torch.tensor([0, 4], device=device)),
            ),
            (
                "length_above_width",
                lambda: model(tokens, torch.tensor([3, 6], device=device)),
            ),
        ]
        for case_name, function in bad_cases:
            records.append(_record_check(case_name, function, (ValueError,)))
    except Exception as error:
        records.append(
            {
                "check": "model_probe",
                "status": "FAIL",
                "exception_type": type(error).__name__,
                "exception_message": str(error),
                "traceback": traceback.format_exc(),
            }
        )
    statuses = {str(record["status"]) for record in records}
    return {
        "name": name,
        "status": "FAIL" if "FAIL" in statuses else "PASS",
        "checks": records,
    }


def _environment(device: torch.device) -> dict[str, object]:
    result: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "python": sys.version,
        "torch": torch.__version__,
        "numpy": numpy.__version__,
        "device": str(device),
        "cuda_available": torch.cuda.is_available(),
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    if device.type == "cuda":
        props = torch.cuda.get_device_properties(device)
        result["device_name"] = props.name
        result["device_memory_bytes"] = props.total_memory
    if device.type == "xpu":
        props = torch.xpu.get_device_properties(device)
        result["device_name"] = props.name
        result["device_memory_bytes"] = getattr(props, "total_memory", None)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--device", required=True, choices=("cpu", "cuda", "xpu")
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--core", choices=CORE_NAMES)
    parser.add_argument("--model", choices=MODEL_NAMES)
    parser.add_argument("--invalid-only", action="store_true")
    args = parser.parse_args()
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable.")
    if device.type == "xpu" and not torch.xpu.is_available():
        raise RuntimeError("Intel XPU is unavailable.")

    core_names = (
        (args.core,) if args.core else (() if args.model else CORE_NAMES)
    )
    model_names = (args.model,) if args.model else MODEL_NAMES
    results = {
        "gap_id": "TG-C07",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "command": "python -m benchmarks.validate_accelerator_inputs "
        + " ".join(sys.argv[1:]),
        "git": git_metadata(),
        "environment": _environment(device),
        "seed": 20261213,
        "protocol": "research/protocols/TG-C07_ACCELERATOR_INPUTS.md",
        "source_hashes": source_hashes(SOURCE_PATHS),
        "cores": [
            _core_case(name, device, args.invalid_only) for name in core_names
        ],
        "models": []
        if args.core
        else [_model_case(name, device) for name in model_names],
    }
    statuses = [item["status"] for item in results["cores"]]
    statuses.extend(item["status"] for item in results["models"])
    results["status"] = (
        "FAIL"
        if "FAIL" in statuses
        else "BLOCKED"
        if "BLOCKED" in statuses
        else "PASS"
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "gap_id": "TG-C07",
                "status": results["status"],
                "output": str(args.output),
            }
        )
    )


if __name__ == "__main__":
    main()
