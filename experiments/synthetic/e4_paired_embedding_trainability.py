"""Compare frozen and trainable lifts on paired E4 recall splits."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict

import torch
from torch import nn

from experiments.synthetic.associative_recall import (
    EPOCHS,
    LEARNING_RATE,
    SequenceSplit,
    make_dataset,
    _train_and_evaluate,
)
from experiments.synthetic.e4_trainable_associative_recall import (
    _make_dense_model,
    _make_e4_model,
)
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)

RUN_SEEDS = (20261226, 20261227, 20261228)
SKETCH_DIM = 32
FEATURE_SIZES = {
    "signature_d3": 1 + 4 + 4**2 + 4**3,
    "e4_r32": 1 + 4 + 4**2 + SKETCH_DIM,
}


class PairedConditionMetrics(TypedDict):
    """Metrics for one paired frozen or trainable condition."""

    initial_train_loss: float
    final_train_loss: float
    test_loss: float
    train_accuracy: float
    test_accuracy: float
    parameter_count: int
    trainable_parameter_count: int
    feature_size: int
    embedding_max_abs_delta: float


class PairedRunRecord(TypedDict):
    """Metrics and dataset sizes for one paired data seed."""

    seed: int
    train_examples: int
    test_examples: int
    train_groups: int
    test_groups: int
    conditions: dict[str, PairedConditionMetrics]


def _freeze_embedding(model: nn.Module) -> None:
    """Freeze the token embedding while leaving the readout trainable."""
    embedding = model.get_submodule("embedding")
    if not isinstance(embedding, nn.Embedding):
        raise TypeError("The model must expose an nn.Embedding module.")
    embedding.weight.requires_grad_(False)


def _make_paired_models(seed: int) -> dict[str, nn.Module]:
    """Build identical initialization pairs that differ only in trainability.

    The dense and E4 models use the same initial token embedding. Within each
    architecture, the frozen model is an exact copy of its trainable model.
    """
    dense_trainable = _make_dense_model(seed)
    dense_frozen = copy.deepcopy(dense_trainable)

    e4_trainable = _make_e4_model(
        seed,
        SKETCH_DIM,
        dense_trainable.embedding.weight.detach(),
    )
    e4_frozen = copy.deepcopy(e4_trainable)

    _freeze_embedding(dense_frozen)
    _freeze_embedding(e4_frozen)
    return {
        "signature_d3_trainable": dense_trainable,
        "signature_d3_frozen": dense_frozen,
        "e4_r32_trainable": e4_trainable,
        "e4_r32_frozen": e4_frozen,
    }


def _train_condition(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    feature_size: int,
) -> PairedConditionMetrics:
    """Fit one model and record its embedding movement."""
    embedding = model.get_submodule("embedding")
    if not isinstance(embedding, nn.Embedding):
        raise TypeError("The model must expose an nn.Embedding module.")
    initial_embedding = embedding.weight.detach().clone()

    metrics = _train_and_evaluate(
        model,
        train_split,
        test_split,
        feature_size,
    )
    embedding_delta = float(
        (embedding.weight.detach() - initial_embedding).abs().max()
    )
    return {
        "initial_train_loss": metrics["initial_train_loss"],
        "final_train_loss": metrics["final_train_loss"],
        "test_loss": metrics["test_loss"],
        "train_accuracy": metrics["train_accuracy"],
        "test_accuracy": metrics["test_accuracy"],
        "parameter_count": metrics["parameter_count"],
        "trainable_parameter_count": sum(
            parameter.numel()
            for parameter in model.parameters()
            if parameter.requires_grad
        ),
        "feature_size": feature_size,
        "embedding_max_abs_delta": embedding_delta,
    }


def _source_hashes() -> dict[str, str]:
    """Hash all implementation and task sources used by this experiment."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/associative_recall.py"),
        Path("experiments/synthetic/e4_trainable_associative_recall.py"),
        Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
        Path("experiments/synthetic/e4_paired_embedding_trainability.py"),
    )
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in source_paths
    }


def _git_commit() -> str | None:
    """Return the current Git revision when available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _summarize_runs(
    runs: list[PairedRunRecord],
) -> dict[str, dict[str, float]]:
    """Summarize losses and accuracies across paired seeds."""
    summary: dict[str, dict[str, float]] = {}
    condition_names = runs[0]["conditions"].keys()
    for condition_name in condition_names:
        metrics = [run["conditions"][condition_name] for run in runs]
        summary[condition_name] = {
            "mean_train_accuracy": sum(
                item["train_accuracy"] for item in metrics
            )
            / len(metrics),
            "mean_test_accuracy": sum(item["test_accuracy"] for item in metrics)
            / len(metrics),
            "mean_test_loss": sum(item["test_loss"] for item in metrics)
            / len(metrics),
            "mean_embedding_max_abs_delta": sum(
                item["embedding_max_abs_delta"] for item in metrics
            )
            / len(metrics),
        }
    return summary


def _paired_embedding_effects(
    runs: list[PairedRunRecord],
) -> dict[str, dict[str, object]]:
    """Compute per-seed trainable-minus-frozen accuracy differences."""
    effects: dict[str, dict[str, object]] = {}
    for architecture in ("signature_d3", "e4_r32"):
        differences = [
            run["conditions"][f"{architecture}_trainable"]["test_accuracy"]
            - run["conditions"][f"{architecture}_frozen"]["test_accuracy"]
            for run in runs
        ]
        effects[architecture] = {
            "per_seed_trainable_minus_frozen": differences,
            "mean_trainable_minus_frozen": sum(differences) / len(differences),
        }
    return effects


def _run_seed(seed: int) -> PairedRunRecord:
    """Evaluate all trainability conditions on one shared data split."""
    train_split, test_split = make_dataset(seed)
    conditions: dict[str, PairedConditionMetrics] = {}
    for condition_name, model in _make_paired_models(seed).items():
        architecture = condition_name.removesuffix("_trainable").removesuffix(
            "_frozen"
        )
        conditions[condition_name] = _train_condition(
            model,
            train_split,
            test_split,
            FEATURE_SIZES[architecture],
        )

    return {
        "seed": seed,
        "train_examples": int(train_split.tokens.shape[0]),
        "test_examples": int(test_split.tokens.shape[0]),
        "train_groups": len(train_split.key_sets),
        "test_groups": len(test_split.key_sets),
        "conditions": conditions,
    }


def run_experiment() -> dict[str, object]:
    """Run the paired embedding-trainability study on CPU."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs = [_run_seed(seed) for seed in RUN_SEEDS]
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "e4_paired_embedding_trainability",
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
        "prior_art_status": (
            "Attributed truncated-signature and TensorSketch mechanisms; "
            "this is a paired trainability ablation, not an originality claim."
        ),
        "dataset": {
            "construction": "compositional associative recall",
            "seeds": list(RUN_SEEDS),
            "sequence_length": 10,
            "train_groups_per_seed": 1024,
            "test_groups_per_seed": 256,
            "examples_per_group": 4,
            "key_sets_disjoint_between_splits": True,
            "count_only_accuracy_reference": 0.25,
        },
        "training": {
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch": True,
            "frozen_initialization": "paired copy of trainable initialization",
            "same_initial_embedding_across_architectures": True,
            "e4_sketch_dim": SKETCH_DIM,
            "parameter_budgets_matched": False,
        },
        "conditions": _summarize_runs(runs),
        "paired_embedding_effects": _paired_embedding_effects(runs),
        "runs": runs,
        "limitations": [
            "Three fresh seeds provide narrow synthetic evidence.",
            "Frozen embeddings are random learned-model initializations, "
            "not orthogonal one-hot lifts.",
            "The study compares embedding trainability only for dense depth "
            "three and E4 width 32.",
            "Parameter budgets differ between architectures.",
            "No runtime, memory, or accelerator comparison is included.",
        ],
    }


def main() -> None:
    """Run the paired study and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/e4_paired_embedding_trainability.json"),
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
