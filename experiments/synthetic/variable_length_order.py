"""Train attributed signature variants on variable-length order data."""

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

RUN_SEEDS = (20261211, 20261212, 20261213)
MIN_SEQUENCE_LENGTH = 8
MAX_SEQUENCE_LENGTH = 24
TRAIN_PAIR_COUNT = 1024
TEST_PAIR_COUNT = 512
EPOCHS = 201
LEARNING_RATE = 0.03
SKETCH_DIMS = (4, 8)
SKETCH_SEED_OFFSET = 50000
FEATURE_SIZES = {
    "signature": 13,
    "log_signature": 7,
    "e2_r4": 11,
    "e2_r8": 15,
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
    train_sequences: int
    test_sequences: int
    conditions: dict[str, ConditionMetrics]


@dataclass(frozen=True)
class SequenceSplit:
    """Hold padded sequences, labels, and their unpadded lengths."""

    tokens: torch.Tensor
    labels: torch.Tensor
    lengths: torch.Tensor


def _sample_sequence(rng: random.Random) -> tuple[int, ...]:
    """Sample one sequence with a unique A/B pair and random distractors."""
    length = rng.randint(MIN_SEQUENCE_LENGTH, MAX_SEQUENCE_LENGTH)
    sequence = [rng.choice((3, 4)) for _ in range(length)]
    a_position, b_position = rng.sample(range(length), 2)
    sequence[a_position] = 1
    sequence[b_position] = 2
    return tuple(sequence)


def _make_split(
    rng: random.Random,
    pair_count: int,
    seen_pair_keys: set[tuple[tuple[int, ...], tuple[int, ...]]],
) -> SequenceSplit:
    """Create a balanced split from unique sequence-reversal pairs."""
    sequences: list[tuple[int, ...]] = []
    labels: list[int] = []

    while len(sequences) < 2 * pair_count:
        sequence = _sample_sequence(rng)
        reversed_sequence = tuple(reversed(sequence))
        if sequence <= reversed_sequence:
            pair_key = (sequence, reversed_sequence)
        else:
            pair_key = (reversed_sequence, sequence)
        if pair_key in seen_pair_keys:
            continue
        seen_pair_keys.add(pair_key)

        for paired_sequence in (sequence, reversed_sequence):
            sequences.append(paired_sequence)
            labels.append(
                int(paired_sequence.index(1) < paired_sequence.index(2))
            )

    tokens = torch.zeros(
        (len(sequences), MAX_SEQUENCE_LENGTH),
        dtype=torch.long,
    )
    lengths = torch.tensor(
        [len(sequence) for sequence in sequences],
        dtype=torch.long,
    )
    for row_index, sequence in enumerate(sequences):
        tokens[row_index, : len(sequence)] = torch.tensor(sequence)

    return SequenceSplit(
        tokens=tokens,
        labels=torch.tensor(labels, dtype=torch.long),
        lengths=lengths,
    )


def make_dataset(seed: int) -> tuple[SequenceSplit, SequenceSplit]:
    """Create disjoint train and test data from reversal-pair samples."""
    rng = random.Random(seed)
    seen_pair_keys: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    train_split = _make_split(rng, TRAIN_PAIR_COUNT, seen_pair_keys)
    test_split = _make_split(rng, TEST_PAIR_COUNT, seen_pair_keys)
    return train_split, test_split


def _make_models(seed: int) -> dict[str, nn.Module]:
    """Build paired feature-map variants with matched token dimensions."""
    config = KSKBLConfig(
        vocab_size=5,
        embedding_dim=3,
        signature_depth=2,
        num_classes=2,
        padding_idx=0,
        append_clock=False,
    )
    models: dict[str, nn.Module] = {}

    torch.manual_seed(seed)
    models["signature"] = KSKBLSequenceClassifier(config)
    torch.manual_seed(seed)
    models["log_signature"] = LogSignatureSequenceClassifier(config)
    for sketch_dim in SKETCH_DIMS:
        torch.manual_seed(seed)
        models[f"e2_r{sketch_dim}"] = SelectiveTensorSketchSequenceClassifier(
            config=config,
            sketch_dim=sketch_dim,
            seed=seed + SKETCH_SEED_OFFSET,
        )
    return models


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
        logits = model(train_split.tokens, train_split.lengths)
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


def _evaluate_split(
    model: nn.Module,
    split: SequenceSplit,
    loss_function: nn.Module,
) -> tuple[float, float]:
    """Return cross-entropy and accuracy for one fully padded split."""
    logits = model(split.tokens, split.lengths)
    loss = float(loss_function(logits, split.labels))
    accuracy = float((logits.argmax(dim=-1) == split.labels).float().mean())
    return loss, accuracy


def _source_hashes() -> dict[str, str]:
    """Hash model and experiment sources used by this experiment."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/variable_length_order.py"),
    )
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in source_paths
    }


def _git_commit() -> str | None:
    """Return the current Git revision when the command is available."""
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
    """Summarize accuracy and loss over the paired run seeds."""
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
    """Run the preregistered paired experiment on CPU."""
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
                    "train_sequences": int(train_split.tokens.shape[0]),
                    "test_sequences": int(test_split.tokens.shape[0]),
                    "conditions": conditions,
                }
            )
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "variable_length_order_learning",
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
            "rule": "class 1 iff token A occurs before token B",
            "minimum_length": MIN_SEQUENCE_LENGTH,
            "maximum_length": MAX_SEQUENCE_LENGTH,
            "train_reversal_pairs": TRAIN_PAIR_COUNT,
            "test_reversal_pairs": TEST_PAIR_COUNT,
            "train_sequences_per_seed": 2 * TRAIN_PAIR_COUNT,
            "test_sequences_per_seed": 2 * TEST_PAIR_COUNT,
            "padding_token_id": 0,
            "distractor_token_ids": [3, 4],
            "disjoint_reversal_pair_splits": True,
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
            "Three-seed synthetic variable-length order-learning check. "
            "The task uses independently sampled reversal pairs and held-out "
            "pairs. Results do not establish broad generalization, runtime "
            "efficiency, or originality."
        ),
    }


def main() -> None:
    """Run the experiment and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/variable_length_order.json"),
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
