"""Train attributed signature variants on compositional recall data."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import random
import statistics
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from kskbl import (
    KSKBLConfig,
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)

RUN_SEEDS = (20261214, 20261215, 20261216)
KEY_IDS = tuple(range(1, 17))
VALUE_IDS = tuple(range(17, 21))
QUERY_MARKER_ID = 21
VOCAB_SIZE = 22
PATH_DIM = 4
TRAIN_GROUP_COUNT = 1024
TEST_GROUP_COUNT = 256
EPOCHS = 301
LEARNING_RATE = 0.01
SKETCH_DIMS = (4, 8)
SKETCH_SEED_OFFSET = 50000
FEATURE_SIZES = {
    "signature_d2": 21,
    "signature_d3": 85,
    "log_signature_d2": 11,
    "e2_r4": 15,
    "e2_r8": 19,
}


class ConditionMetrics(TypedDict):
    """Metrics recorded for one trained classifier."""

    initial_train_loss: float
    final_train_loss: float
    test_loss: float
    train_accuracy: float
    test_accuracy: float
    parameter_count: int
    feature_size: int


class RunRecord(TypedDict):
    """Metrics and dataset sizes for one paired seed."""

    seed: int
    train_examples: int
    test_examples: int
    train_groups: int
    test_groups: int
    conditions: dict[str, ConditionMetrics]


@dataclass(frozen=True)
class SequenceSplit:
    """Hold token sequences, labels, and disjoint key-set group IDs."""

    tokens: torch.Tensor
    labels: torch.Tensor
    key_sets: tuple[tuple[int, ...], ...]


def _sample_group(
    rng: random.Random,
    seen_key_sets: set[tuple[int, ...]],
) -> tuple[list[tuple[int, ...]], list[int], tuple[int, ...]]:
    """Create four queries over one key set with identical token counts."""
    while True:
        key_set = tuple(sorted(rng.sample(KEY_IDS, 4)))
        if key_set not in seen_key_sets:
            seen_key_sets.add(key_set)
            break

    key_order = list(key_set)
    rng.shuffle(key_order)
    query_key = rng.choice(key_order)
    value_order = rng.sample(VALUE_IDS, len(VALUE_IDS))
    sequences = []
    labels = []

    for rotation in range(len(VALUE_IDS)):
        bindings = {
            key: value_order[(position + rotation) % len(VALUE_IDS)]
            for position, key in enumerate(key_order)
        }
        sequence = tuple(
            token_id for key in key_order for token_id in (key, bindings[key])
        ) + (QUERY_MARKER_ID, query_key)
        sequences.append(sequence)
        labels.append(bindings[query_key] - VALUE_IDS[0])

    if len(set(labels)) != len(VALUE_IDS):
        raise AssertionError("Each group must contain all value labels.")

    return sequences, labels, key_set


def _make_split(
    rng: random.Random,
    group_count: int,
    seen_key_sets: set[tuple[int, ...]],
) -> SequenceSplit:
    """Create a balanced split with no repeated key set."""
    sequences: list[tuple[int, ...]] = []
    labels: list[int] = []
    split_key_sets = []

    for _ in range(group_count):
        group_sequences, group_labels, key_set = _sample_group(
            rng,
            seen_key_sets,
        )
        sequences.extend(group_sequences)
        labels.extend(group_labels)
        split_key_sets.append(key_set)

    tokens = torch.tensor(sequences, dtype=torch.long)
    return SequenceSplit(
        tokens=tokens,
        labels=torch.tensor(labels, dtype=torch.long),
        key_sets=tuple(split_key_sets),
    )


def make_dataset(seed: int) -> tuple[SequenceSplit, SequenceSplit]:
    """Create disjoint training and test key-set groups."""
    rng = random.Random(seed)
    seen_key_sets: set[tuple[int, ...]] = set()
    train_split = _make_split(rng, TRAIN_GROUP_COUNT, seen_key_sets)
    test_split = _make_split(rng, TEST_GROUP_COUNT, seen_key_sets)
    return train_split, test_split


def _make_models(seed: int) -> dict[str, nn.Module]:
    """Build all feature conditions with a shared input configuration."""
    models: dict[str, nn.Module] = {}
    for depth in (2, 3):
        config = KSKBLConfig(
            vocab_size=VOCAB_SIZE,
            embedding_dim=PATH_DIM,
            signature_depth=depth,
            num_classes=len(VALUE_IDS),
            padding_idx=0,
            append_clock=False,
        )
        torch.manual_seed(seed)
        models[f"signature_d{depth}"] = KSKBLSequenceClassifier(config)

    depth_two_config = KSKBLConfig(
        vocab_size=VOCAB_SIZE,
        embedding_dim=PATH_DIM,
        signature_depth=2,
        num_classes=len(VALUE_IDS),
        padding_idx=0,
        append_clock=False,
    )
    torch.manual_seed(seed)
    models["log_signature_d2"] = LogSignatureSequenceClassifier(
        depth_two_config
    )
    for sketch_dim in SKETCH_DIMS:
        torch.manual_seed(seed)
        models[f"e2_r{sketch_dim}"] = SelectiveTensorSketchSequenceClassifier(
            config=depth_two_config,
            sketch_dim=sketch_dim,
            seed=seed + SKETCH_SEED_OFFSET,
        )
    return models


def _evaluate_split(
    model: nn.Module,
    split: SequenceSplit,
    loss_function: nn.Module,
) -> tuple[float, float]:
    """Return cross-entropy and accuracy on one split."""
    logits = model(split.tokens)
    loss = float(loss_function(logits, split.labels))
    accuracy = float((logits.argmax(dim=-1) == split.labels).float().mean())
    return loss, accuracy


def _train_and_evaluate(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    feature_size: int,
) -> ConditionMetrics:
    """Train one full-batch classifier and return held-out metrics."""
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_loss = 0.0

    for epoch in range(EPOCHS):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = model(train_split.tokens)
        loss = loss_function(logits, train_split.labels)
        if epoch == 0:
            initial_loss = float(loss.detach())
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.inference_mode():
        final_train_loss, train_accuracy = _evaluate_split(
            model,
            train_split,
            loss_function,
        )
        test_loss, test_accuracy = _evaluate_split(
            model,
            test_split,
            loss_function,
        )

    return {
        "initial_train_loss": initial_loss,
        "final_train_loss": final_train_loss,
        "test_loss": test_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "parameter_count": sum(
            parameter.numel() for parameter in model.parameters()
        ),
        "feature_size": feature_size,
    }


def _source_hashes() -> dict[str, str]:
    """Hash the model and experiment sources used by this run."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/associative_recall.py"),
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
    runs: list[RunRecord],
) -> dict[str, dict[str, float]]:
    """Summarize test accuracy and loss over paired seeds."""
    summary: dict[str, dict[str, float]] = {}
    condition_names = runs[0]["conditions"].keys()
    for condition_name in condition_names:
        condition_runs = [run["conditions"][condition_name] for run in runs]
        test_accuracies = [item["test_accuracy"] for item in condition_runs]
        test_losses = [item["test_loss"] for item in condition_runs]
        summary[condition_name] = {
            "mean_test_accuracy": statistics.mean(test_accuracies),
            "population_std_test_accuracy": statistics.pstdev(test_accuracies),
            "mean_test_loss": statistics.mean(test_losses),
        }
    return summary


def run_experiment() -> dict[str, object]:
    """Run the preregistered associative-recall comparison on CPU."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs: list[RunRecord] = []
        for seed in RUN_SEEDS:
            train_split, test_split = make_dataset(seed)
            conditions: dict[str, ConditionMetrics] = {}
            for name, model in _make_models(seed).items():
                conditions[name] = _train_and_evaluate(
                    model,
                    train_split,
                    test_split,
                    FEATURE_SIZES[name],
                )
            runs.append(
                {
                    "seed": seed,
                    "train_examples": int(train_split.tokens.shape[0]),
                    "test_examples": int(test_split.tokens.shape[0]),
                    "train_groups": len(train_split.key_sets),
                    "test_groups": len(test_split.key_sets),
                    "conditions": conditions,
                }
            )
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "compositional_associative_recall",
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
            "rule": "return the value bound to the final query key",
            "keys_per_group": 4,
            "key_vocabulary_size": len(KEY_IDS),
            "value_vocabulary_size": len(VALUE_IDS),
            "sequence_length": 10,
            "train_groups": TRAIN_GROUP_COUNT,
            "test_groups": TEST_GROUP_COUNT,
            "examples_per_group": len(VALUE_IDS),
            "train_examples_per_seed": TRAIN_GROUP_COUNT * len(VALUE_IDS),
            "test_examples_per_seed": TEST_GROUP_COUNT * len(VALUE_IDS),
            "bag_of_token_accuracy_ceiling": 1 / len(VALUE_IDS),
            "key_sets_disjoint_between_splits": True,
        },
        "training": {
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "seeds": list(RUN_SEEDS),
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
            "sketch_dims": list(SKETCH_DIMS),
            "paired_conditions": True,
            "full_batch": True,
        },
        "runs": runs,
        "summary": _summarize_runs(runs),
        "scope": (
            "Three-seed synthetic associative-recall comparison on held-out "
            "key-set combinations. Results do not establish broad sequence "
            "generalization, hardware performance, or originality."
        ),
    }


def main() -> None:
    """Run the experiment and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/associative_recall.json"),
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
