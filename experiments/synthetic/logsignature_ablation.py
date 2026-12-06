"""Compare the attributed signature and log-signature feature maps."""

from __future__ import annotations

# The baseline-compatible training loop keeps paired conditions auditable.
# pylint: disable=duplicate-code

import argparse
import hashlib
import json
import platform
import statistics
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _make_dataset,
    _working_tree_dirty,
)
from kskbl import (
    KSKBLConfig,
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
)

SEEDS = (20261206, 20261207, 20261208, 20261209, 20261210)
EPOCHS = 301
LEARNING_RATE = 0.03


def _train_and_evaluate(
    model: nn.Module,
    train_tokens: torch.Tensor,
    train_labels: torch.Tensor,
    test_tokens: torch.Tensor,
    test_labels: torch.Tensor,
) -> dict[str, float | int]:
    """Train one classifier and return its fixed-split metrics."""
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_loss = None

    for _ in range(EPOCHS):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = model(train_tokens)
        loss = loss_function(logits, train_labels)
        if initial_loss is None:
            initial_loss = float(loss.detach())
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.inference_mode():
        train_logits = model(train_tokens)
        test_logits = model(test_tokens)
        final_loss = float(loss_function(train_logits, train_labels))
        train_accuracy = float(
            (train_logits.argmax(dim=-1) == train_labels).float().mean()
        )
        test_accuracy = float(
            (test_logits.argmax(dim=-1) == test_labels).float().mean()
        )

    return {
        "initial_train_loss": initial_loss,
        "final_train_loss": final_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "parameter_count": sum(
            parameter.numel() for parameter in model.parameters()
        ),
        "feature_size": model.core.feature_size,
    }


def _run_seed(seed: int) -> dict[str, object]:
    """Evaluate both feature maps on the same split and seed."""
    train_tokens, train_labels, test_tokens, test_labels = _make_dataset(seed)
    config = KSKBLConfig(
        vocab_size=3,
        embedding_dim=3,
        signature_depth=2,
        num_classes=2,
        append_clock=True,
    )
    results = {}

    for name, model_type in (
        ("signature", KSKBLSequenceClassifier),
        ("log_signature", LogSignatureSequenceClassifier),
    ):
        torch.manual_seed(seed)
        model = model_type(config)
        results[name] = _train_and_evaluate(
            model,
            train_tokens,
            train_labels,
            test_tokens,
            test_labels,
        )

    return {
        "seed": seed,
        "train_sequences": int(train_tokens.shape[0]),
        "test_sequences": int(test_tokens.shape[0]),
        "conditions": results,
    }


def _source_hashes() -> dict[str, str]:
    """Hash the source files that define both model variants and this run."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/sequence_order.py"),
        Path("experiments/synthetic/logsignature_ablation.py"),
    )
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in source_paths
    }


def _git_commit() -> str | None:
    """Return the current repository revision when Git is available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def run_experiment() -> dict[str, object]:
    """Run a paired five-seed synthetic comparison."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs = [_run_seed(seed) for seed in SEEDS]
    finally:
        torch.set_num_threads(previous_threads)

    summaries = {}
    for condition in ("signature", "log_signature"):
        accuracies = [
            run["conditions"][condition]["test_accuracy"] for run in runs
        ]
        summaries[condition] = {
            "mean_test_accuracy": statistics.mean(accuracies),
            "population_std_test_accuracy": statistics.pstdev(accuracies),
        }

    return {
        "experiment": "depth_two_signature_vs_log_signature",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "working_tree_dirty": _working_tree_dirty(),
        "source_sha256": _source_hashes(),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "torch_num_threads": 1,
        "dataset": {
            "rule": "class 1 iff token 0 occurs before token 1",
            "sequence_length": 5,
            "unique_sequences": 20,
        },
        "training": {
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "seeds": list(SEEDS),
            "paired_splits": True,
        },
        "runs": runs,
        "summary": summaries,
        "scope": (
            "Small paired capability check. It compares task behavior and "
            "feature width, not algorithm originality or hardware speed."
        ),
    }


def main() -> None:
    """Run the comparison and write its metadata and metrics as JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/logsignature_ablation.json"),
    )
    args = parser.parse_args()

    result = run_experiment()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
