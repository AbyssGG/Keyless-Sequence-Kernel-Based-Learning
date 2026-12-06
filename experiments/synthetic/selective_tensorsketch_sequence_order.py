"""Train attributed signature variants on a held-out event-order task."""

from __future__ import annotations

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

from experiments.synthetic.logsignature_ablation import (
    EPOCHS,
    LEARNING_RATE,
    SEEDS,
    _train_and_evaluate,
)
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _make_dataset,
    _working_tree_dirty,
)
from kskbl import (
    KSKBLConfig,
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)

SKETCH_DIMS = (4, 10)
SKETCH_SEED_OFFSET = 50000


def _run_seed(seed: int) -> dict[str, object]:
    """Train all feature variants on one shared split and seed."""
    train_tokens, train_labels, test_tokens, test_labels = _make_dataset(seed)
    config = KSKBLConfig(
        vocab_size=3,
        embedding_dim=3,
        signature_depth=2,
        num_classes=2,
        append_clock=True,
    )
    conditions = {}
    condition_names = ["signature", "log_signature"]
    condition_names.extend(
        f"selective_tensorsketch_r{sketch_dim}" for sketch_dim in SKETCH_DIMS
    )
    for name in condition_names:
        torch.manual_seed(seed)
        if name == "signature":
            model = KSKBLSequenceClassifier(config)
        elif name == "log_signature":
            model = LogSignatureSequenceClassifier(config)
        else:
            sketch_dim = int(name.rsplit("_r", maxsplit=1)[1])
            model = SelectiveTensorSketchSequenceClassifier(
                config=config,
                sketch_dim=sketch_dim,
                seed=seed + SKETCH_SEED_OFFSET,
            )
        conditions[name] = _train_and_evaluate(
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
        "conditions": conditions,
    }


def _source_hashes() -> dict[str, str]:
    """Hash model and experiment sources used for this run."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/sequence_order.py"),
        Path("experiments/synthetic/logsignature_ablation.py"),
        Path("experiments/synthetic/selective_tensorsketch_sequence_order.py"),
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


def _summarize_runs(
    runs: list[dict[str, object]],
) -> dict[str, dict[str, float]]:
    """Summarize per-condition training and test accuracy across seeds."""
    summaries = {}
    condition_names = runs[0]["conditions"].keys()
    for condition_name in condition_names:
        condition_runs = [run["conditions"][condition_name] for run in runs]
        test_accuracies = [item["test_accuracy"] for item in condition_runs]
        train_accuracies = [item["train_accuracy"] for item in condition_runs]
        summaries[condition_name] = {
            "mean_train_accuracy": statistics.mean(train_accuracies),
            "mean_test_accuracy": statistics.mean(test_accuracies),
            "population_std_test_accuracy": statistics.pstdev(test_accuracies),
        }
    return summaries


def run_experiment() -> dict[str, object]:
    """Run paired end-to-end training on five small event-order splits."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs = [_run_seed(seed) for seed in SEEDS]
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "selective_tensorsketch_sequence_order",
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
            "train_sequences_per_seed": 16,
            "test_sequences_per_seed": 4,
        },
        "training": {
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "seeds": list(SEEDS),
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
            "sketch_dims": list(SKETCH_DIMS),
            "paired_splits": True,
        },
        "runs": runs,
        "summary": _summarize_runs(runs),
        "scope": (
            "Five-seed synthetic capability check with trainable token "
            "embeddings and classifier readouts. It does not establish broad "
            "generalization, hardware performance, or originality."
        ),
    }


def main() -> None:
    """Run training and write the experiment record as JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/selective_tensorsketch_sequence_order.json"),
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
