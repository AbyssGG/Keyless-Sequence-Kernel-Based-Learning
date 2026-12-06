"""Confirm the Phase 8 Transformer baseline reaches PyTorch SDPA."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.phase8_comparative_evaluation import (
    CausalTransformerClassifier,
)
from experiments.synthetic.run_artifacts import git_metadata, source_hashes

SOURCE_PATHS = (
    Path("benchmarks/validate_sdpa_baseline.py"),
    Path("experiments/synthetic/phase8_comparative_evaluation.py"),
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", choices=("cpu", "cuda"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable.")

    torch.manual_seed(20261215)
    model = CausalTransformerClassifier().to(device)
    tokens = torch.tensor(
        [[1, 3, 2, 4, 1, 0, 0, 0], [2, 4, 3, 1, 2, 4, 0, 0]],
        device=device,
    )
    lengths = torch.tensor([5, 6], device=device)
    labels = torch.tensor([0, 1], device=device)
    activities = [torch.profiler.ProfilerActivity.CPU]
    if device.type == "cuda":
        activities.append(torch.profiler.ProfilerActivity.CUDA)
    result: dict[str, object] = {
        "test_id": "TG-P04",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "command": f'"{sys.executable}" -m benchmarks.validate_sdpa_baseline --device {device.type}',
        "git": git_metadata(),
        "environment": {
            "platform": platform.platform(),
            "python": sys.version,
            "torch": torch.__version__,
            "numpy": numpy.__version__,
            "device": str(device),
            "device_name": (
                torch.cuda.get_device_properties(device).name
                if device.type == "cuda"
                else platform.processor()
            ),
        },
        "source_hashes": source_hashes(SOURCE_PATHS),
        "prior_experiment": "results/phase8_comparative_evaluation.json",
        "prior_experiment_note": "Paired three-seed variable-length order task; source hash must match this checkout before treating prior quality metrics as directly attributable.",
        "seed": 20261215,
        "shape": list(tokens.shape),
        "model": "CausalTransformerClassifier (PyTorch TransformerEncoderLayer, one causal layer, one head, model_dim=2, FFN_dim=2)",
        "attribution": "Vaswani et al. (2017), as cited by the existing Phase 8 experiment; implementation uses PyTorch native TransformerEncoderLayer.",
    }
    try:
        with torch.profiler.profile(
            activities=activities,
            record_shapes=True,
            profile_memory=True,
        ) as profiler:
            logits = model(tokens, lengths)
            loss = torch.nn.functional.cross_entropy(logits, labels)
            loss.backward()
            if device.type == "cuda":
                torch.cuda.synchronize()
        keys = sorted(
            {
                event.key
                for event in profiler.key_averages(group_by_input_shape=True)
            }
        )
        sdpa_events = [key for key in keys if "scaled_dot_product" in key]
        result.update(
            {
                "status": "PASS" if sdpa_events else "FAIL",
                "finite_logits": bool(torch.isfinite(logits).all().item()),
                "finite_gradients": all(
                    parameter.grad is None
                    or bool(torch.isfinite(parameter.grad).all().item())
                    for parameter in model.parameters()
                ),
                "parameter_count": sum(
                    parameter.numel() for parameter in model.parameters()
                ),
                "sdpa_operator_events": sdpa_events,
                "profiler_operator_keys": keys,
                "profile_scope": "one forward and backward; profiler overhead is not a latency benchmark",
            }
        )
    except Exception as error:
        result.update(
            {
                "status": "FAIL",
                "exception_type": type(error).__name__,
                "exception_message": str(error),
                "traceback": traceback.format_exc(),
            }
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "test_id": "TG-P04",
                "status": result["status"],
                "output": str(args.output),
            }
        )
    )


if __name__ == "__main__":
    main()
