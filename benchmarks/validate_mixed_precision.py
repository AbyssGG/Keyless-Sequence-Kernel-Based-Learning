"""Measure CUDA/XPU mixed-precision parity and task quality for TG-C05."""

from __future__ import annotations

import argparse
import copy
import json
import platform
import statistics
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

import torch
from torch.nn import functional as F

from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from kskbl.config import KSKBLConfig
from kskbl.model import KSKBLSequenceClassifier

SEEDS = (20261209, 20261210, 20261211)
DTYPES = {"fp16": torch.float16, "bf16": torch.bfloat16}
SOURCE_PATHS = (
    Path("benchmarks/validate_mixed_precision.py"),
    Path("kskbl/config.py"),
    Path("kskbl/core.py"),
    Path("kskbl/model.py"),
)


def _sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    else:
        torch.xpu.synchronize(device)


def _make_task(
    count: int,
    seed: int,
    length: int = 8,
) -> tuple[torch.Tensor, torch.Tensor]:
    generator = torch.Generator(device="cpu").manual_seed(seed)
    tokens = torch.randint(3, 5, (count, length), generator=generator)
    labels = torch.arange(count, dtype=torch.long) % 2
    labels = labels[torch.randperm(count, generator=generator)]
    for index, label in enumerate(labels):
        positions = torch.randperm(length, generator=generator)[:2].tolist()
        early, late = sorted(positions)
        if int(label) == 1:
            tokens[index, early] = 1
            tokens[index, late] = 2
        else:
            tokens[index, early] = 2
            tokens[index, late] = 1
    return tokens, labels


def _max_gradient_relative_error(
    mixed: KSKBLSequenceClassifier,
    reference: KSKBLSequenceClassifier,
) -> float:
    relative_errors = []
    for (_, mixed_parameter), (_, ref_parameter) in zip(
        mixed.named_parameters(),
        reference.named_parameters(),
        strict=True,
    ):
        if mixed_parameter.grad is None or ref_parameter.grad is None:
            continue
        actual = mixed_parameter.grad.detach().float().double()
        expected = ref_parameter.grad.detach().double()
        denominator = expected.abs().clamp_min(1e-6)
        relative_errors.append(((actual - expected).abs() / denominator).max())
    if not relative_errors:
        return 0.0
    return float(torch.stack(relative_errors).max().item())


def _run_seed(
    *,
    device: torch.device,
    dtype_name: str,
    seed: int,
) -> dict[str, object]:
    dtype = DTYPES[dtype_name]
    train_tokens, train_labels = _make_task(64, seed + 200)
    test_tokens, test_labels = _make_task(128, seed + 400)
    train_tokens, train_labels = train_tokens.to(device), train_labels.to(
        device
    )
    test_tokens, test_labels = test_tokens.to(device), test_labels.to(device)
    config = KSKBLConfig(
        vocab_size=5,
        embedding_dim=4,
        signature_depth=2,
        num_classes=2,
        append_clock=False,
    )
    torch.manual_seed(seed + 1000)
    reference = KSKBLSequenceClassifier(config).to(
        device=device, dtype=torch.float32
    )
    mixed = copy.deepcopy(reference).to(device=device, dtype=dtype)

    parity_tokens = train_tokens[:16]
    parity_labels = train_labels[:16]
    reference.zero_grad(set_to_none=True)
    mixed.zero_grad(set_to_none=True)
    reference_logits = reference(parity_tokens)
    mixed_logits = mixed(parity_tokens)
    F.cross_entropy(reference_logits.float(), parity_labels).backward()
    F.cross_entropy(mixed_logits.float(), parity_labels).backward()
    output_difference = (
        mixed_logits.detach().float() - reference_logits.detach()
    ).abs()
    output_error = float(output_difference.max().item())
    output_mean_error = float(output_difference.mean().item())
    gradient_error = _max_gradient_relative_error(mixed, reference)

    reference.zero_grad(set_to_none=True)
    model = copy.deepcopy(reference).to(device=device, dtype=dtype)
    reference_optimizer = torch.optim.Adam(
        reference.parameters(), lr=0.03, eps=1e-4
    )
    optimizer = torch.optim.Adam(model.parameters(), lr=0.03, eps=1e-4)

    def evaluate(
        candidate: KSKBLSequenceClassifier,
    ) -> tuple[float, float, bool]:
        candidate.eval()
        with torch.no_grad():
            logits = candidate(test_tokens)
            loss = float(F.cross_entropy(logits.float(), test_labels).item())
            accuracy = float(
                (logits.argmax(dim=-1) == test_labels).float().mean().item()
            )
            finite = (
                bool(torch.isfinite(logits).all().item())
                and torch.isfinite(torch.tensor(loss)).item()
            )
        candidate.train()
        return loss, accuracy, finite

    initial_loss, initial_accuracy, initial_finite = evaluate(model)
    fp32_initial_loss, fp32_initial_accuracy, fp32_initial_finite = evaluate(
        reference
    )
    started = time.perf_counter()
    for _ in range(60):
        reference_optimizer.zero_grad(set_to_none=True)
        fp32_logits = reference(train_tokens)
        fp32_loss = F.cross_entropy(fp32_logits, train_labels)
        fp32_loss.backward()
        reference_optimizer.step()
        optimizer.zero_grad(set_to_none=True)
        logits = model(train_tokens)
        loss = F.cross_entropy(logits.float(), train_labels)
        loss.backward()
        optimizer.step()
    _sync(device)
    elapsed = time.perf_counter() - started
    final_loss, final_accuracy, final_finite = evaluate(model)
    fp32_final_loss, fp32_final_accuracy, fp32_final_finite = evaluate(
        reference
    )
    gradients_finite = all(
        parameter.grad is None
        or bool(torch.isfinite(parameter.grad).all().item())
        for parameter in model.parameters()
    )
    return {
        "seed": seed,
        "train_count": int(train_tokens.shape[0]),
        "test_count": int(test_tokens.shape[0]),
        "sequence_length": int(train_tokens.shape[1]),
        "updates": 60,
        "optimizer": "Adam(lr=0.03, eps=1e-4)",
        "initial_max_absolute_logit_error": output_error,
        "initial_mean_absolute_logit_error": output_mean_error,
        "initial_max_relative_parameter_gradient_error": gradient_error,
        "max_absolute_logit_tolerance": 1e-2 if dtype_name == "fp16" else 5e-2,
        "max_relative_gradient_tolerance": 5e-2
        if dtype_name == "fp16"
        else 1e-1,
        "initial_loss": initial_loss,
        "initial_accuracy": initial_accuracy,
        "final_loss": final_loss,
        "final_accuracy": final_accuracy,
        "fp32_initial_loss": fp32_initial_loss,
        "fp32_initial_accuracy": fp32_initial_accuracy,
        "fp32_final_loss": fp32_final_loss,
        "fp32_final_accuracy": fp32_final_accuracy,
        "training_seconds": elapsed,
        "logits_and_gradients_finite": (
            initial_finite
            and final_finite
            and fp32_initial_finite
            and fp32_final_finite
            and gradients_finite
        ),
        "output_within_tolerance": output_error
        <= (1e-2 if dtype_name == "fp16" else 5e-2),
        "gradient_within_tolerance": gradient_error
        <= (5e-2 if dtype_name == "fp16" else 1e-1),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", required=True, choices=("cuda", "xpu"))
    parser.add_argument("--dtype", required=True, choices=("fp16", "bf16"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable.")
    if device.type == "xpu" and not torch.xpu.is_available():
        raise RuntimeError("Intel XPU is unavailable.")
    records = []
    failure = None
    failure_status = None
    started = time.perf_counter()
    try:
        for seed in SEEDS:
            records.append(
                _run_seed(device=device, dtype_name=args.dtype, seed=seed)
            )
    except Exception as error:
        message = str(error).lower()
        if "out of memory" in message:
            failure_status = "BLOCKED"
        elif any(
            term in message
            for term in ("not implemented", "not supported", "unsupported")
        ):
            failure_status = "SKIP"
        else:
            failure_status = "FAIL"
        failure = {
            "exception": repr(error),
            "traceback": traceback.format_exc(),
        }
    elapsed = time.perf_counter() - started
    checks = [
        record["logits_and_gradients_finite"]
        and record["output_within_tolerance"]
        and record["gradient_within_tolerance"]
        for record in records
    ]
    status = (
        failure_status
        if failure
        else "FAIL"
        if any(not value for value in checks)
        else "PASS"
    )
    commit, dirty = git_metadata()
    hardware: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "device": str(device),
        "device_name": (
            torch.cuda.get_device_name(device)
            if device.type == "cuda"
            else torch.xpu.get_device_name(device)
        ),
        "python": sys.version,
        "torch": torch.__version__,
        "cuda_runtime": torch.version.cuda,
        "torch_intraop_threads": torch.get_num_threads(),
    }
    payload = {
        "experiment": "tg_c05_mixed_precision",
        "test_id": "TG-C05",
        "status": status,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": commit,
        "working_tree_dirty": dirty,
        "command": (
            f'"{sys.executable}" -m benchmarks.validate_mixed_precision '
            f"--device {args.device} --dtype {args.dtype} --output {args.output}"
        ),
        "hardware": hardware,
        "protocol": "research/protocols/TG-C05_MIXED_PRECISION.md",
        "dtype": args.dtype,
        "elapsed_seconds": elapsed,
        "source_sha256": source_hashes(SOURCE_PATHS),
        "records": records,
        "execution_exception": failure,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(payload, indent=2))
    if status == "FAIL" and failure is None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
