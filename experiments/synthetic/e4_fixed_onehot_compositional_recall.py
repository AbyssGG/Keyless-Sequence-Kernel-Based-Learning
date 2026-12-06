"""Evaluate frozen signature features on compositional recall data."""

from __future__ import annotations

import argparse
import statistics
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.associative_recall import (
    EPOCHS,
    LEARNING_RATE,
    TEST_GROUP_COUNT,
    TRAIN_GROUP_COUNT,
    VOCAB_SIZE,
    ConditionMetrics,
    RunRecord,
    VALUE_IDS,
    make_dataset,
)
from experiments.synthetic.associative_recall_one_hot import (
    _runtime_metadata,
    _single_cpu_thread,
    _write_result,
)
from experiments.synthetic.compositional_recall_utils import (
    make_run_record,
    train_fixed_feature_readout,
)
from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from kskbl.core import TruncatedSignatureCore

RUN_SEEDS = (20261223, 20261224, 20261225)
SKETCH_DIMS = (128, 256, 512, 1024)
SKETCH_SEED_OFFSET = 400000
FIXED_PATH_DIM = VOCAB_SIZE - 1
CLASS_COUNT = len(VALUE_IDS)
FEATURE_BATCH_SIZE = 16
SEQUENCE_LENGTH = 10


def make_one_hot_lift() -> torch.Tensor:
    """Create an orthogonal lift for all non-padding task tokens."""
    embedding = torch.zeros(VOCAB_SIZE, FIXED_PATH_DIM)
    embedding[1:] = torch.eye(FIXED_PATH_DIM)
    return embedding


def extract_final_features(
    core: nn.Module,
    token_ids: torch.Tensor,
    embedding: torch.Tensor,
) -> torch.Tensor:
    """Extract final-prefix features in bounded batches.

    Args:
        core: Dense or compressed depth-three signature core.
        token_ids: Integer tensor with shape [example_count, sequence_length].
        embedding: Fixed one-hot lift with shape [vocabulary, path_dim].

    Returns:
        Detached features with shape [example_count, feature_size].

    Raises:
        ValueError: If token_ids or embedding has an invalid shape.
    """
    if token_ids.ndim != 2 or token_ids.shape[1] != SEQUENCE_LENGTH:
        raise ValueError("token_ids must have shape [examples, 10].")
    if embedding.shape != (VOCAB_SIZE, FIXED_PATH_DIM):
        raise ValueError("embedding has an incompatible shape.")

    feature_batches = []
    for start in range(0, token_ids.shape[0], FEATURE_BATCH_SIZE):
        batch_tokens = token_ids[start : start + FEATURE_BATCH_SIZE]
        increments = embedding[batch_tokens]
        with torch.no_grad():
            prefix_features, _ = cast(
                tuple[torch.Tensor, object],
                core(increments),
            )
        feature_batches.append(prefix_features[:, -1].detach())
    return torch.cat(feature_batches, dim=0)


def _summarize_runs(
    runs: list[RunRecord],
) -> dict[str, dict[str, float]]:
    """Summarize readout accuracy and loss across data seeds."""
    summary: dict[str, dict[str, float]] = {}
    condition_names = runs[0]["conditions"].keys()
    for name in condition_names:
        metrics = [run["conditions"][name] for run in runs]
        accuracies = [item["test_accuracy"] for item in metrics]
        losses = [item["test_loss"] for item in metrics]
        summary[name] = {
            "mean_test_accuracy": statistics.mean(accuracies),
            "population_std_test_accuracy": statistics.pstdev(accuracies),
            "mean_test_loss": statistics.mean(losses),
        }
    return summary


def _run_seed(
    seed: int,
    embedding: torch.Tensor,
) -> RunRecord:
    """Evaluate all fixed feature conditions on one generated split."""
    train_split, test_split = make_dataset(seed)
    conditions: dict[str, ConditionMetrics] = {}
    dense_core = TruncatedSignatureCore(FIXED_PATH_DIM, depth=3)
    dense_train = extract_final_features(
        dense_core,
        train_split.tokens,
        embedding,
    )
    dense_test = extract_final_features(
        dense_core,
        test_split.tokens,
        embedding,
    )
    conditions["signature_d3_exact"] = train_fixed_feature_readout(
        dense_train,
        train_split.labels,
        dense_test,
        test_split.labels,
        seed,
    )

    for sketch_dim in SKETCH_DIMS:
        core = RecursiveSignature3TensorSketch(
            FIXED_PATH_DIM,
            sketch_dim,
            seed + SKETCH_SEED_OFFSET + sketch_dim,
        )
        train_features = extract_final_features(
            core,
            train_split.tokens,
            embedding,
        )
        test_features = extract_final_features(
            core,
            test_split.tokens,
            embedding,
        )
        conditions[f"e4_r{sketch_dim}"] = train_fixed_feature_readout(
            train_features,
            train_split.labels,
            test_features,
            test_split.labels,
            seed,
        )

    return make_run_record(seed, train_split, test_split, conditions)


def run_experiment() -> dict[str, object]:
    """Run the frozen-feature comparison on fresh CPU data seeds."""
    embedding = make_one_hot_lift()
    with _single_cpu_thread():
        runs = [_run_seed(seed, embedding) for seed in RUN_SEEDS]

    exact_feature_size = (
        1 + FIXED_PATH_DIM + FIXED_PATH_DIM**2 + FIXED_PATH_DIM**3
    )
    feature_sizes = {
        "signature_d3_exact": exact_feature_size,
        **{
            f"e4_r{sketch_dim}": (
                1 + FIXED_PATH_DIM + FIXED_PATH_DIM**2 + sketch_dim
            )
            for sketch_dim in SKETCH_DIMS
        },
    }
    parameter_counts = {
        name: feature_size * CLASS_COUNT + CLASS_COUNT
        for name, feature_size in feature_sizes.items()
    }
    return {
        "experiment": "e4_fixed_onehot_compositional_recall",
        **_runtime_metadata(
            (
                Path(
                    "experiments/synthetic/"
                    "e4_fixed_onehot_compositional_recall.py"
                ),
                Path("experiments/synthetic/associative_recall.py"),
                Path(
                    "experiments/synthetic/"
                    "recursive_signature3_tensorsketch.py"
                ),
                Path("experiments/synthetic/compositional_recall_utils.py"),
            )
        ),
        "prior_art_status": (
            "Attributed recursive TensorSketch signature adaptation; no "
            "originality claim."
        ),
        "dataset": {
            "construction": "compositional associative recall",
            "seeds": list(RUN_SEEDS),
            "sequence_length": SEQUENCE_LENGTH,
            "path_dimension": FIXED_PATH_DIM,
            "train_groups_per_seed": TRAIN_GROUP_COUNT,
            "test_groups_per_seed": TEST_GROUP_COUNT,
            "examples_per_group": len(VALUE_IDS),
            "key_sets_disjoint_between_splits": True,
            "count_only_accuracy_reference": 1.0 / CLASS_COUNT,
            "feature_extraction_batch_size": FEATURE_BATCH_SIZE,
        },
        "training": {
            "readout": "linear classifier",
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch": True,
            "frozen_embedding": True,
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
            "sketch_dims": list(SKETCH_DIMS),
            "parameter_budgets_matched": False,
        },
        "feature_sizes": feature_sizes,
        "readout_parameter_counts": parameter_counts,
        "state_coordinate_counts_per_sequence": feature_sizes,
        "runs": runs,
        "summary": _summarize_runs(runs),
        "scope": (
            "Frozen one-hot representation diagnostic on one synthetic "
            "task. It isolates feature/readout behavior from embedding "
            "optimization and does not establish broad capability, speed, "
            "or originality."
        ),
    }


def main() -> None:
    """Run the experiment and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/e4_fixed_onehot_compositional_recall.json"),
    )
    args = parser.parse_args()
    _write_result(args.output, run_experiment())


if __name__ == "__main__":
    main()
