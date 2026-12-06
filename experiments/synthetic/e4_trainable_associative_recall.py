"""Train an E4 TensorSketch classifier on compositional recall data."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.associative_recall import (
    ConditionMetrics,
    EPOCHS as BASELINE_EPOCHS,
    LEARNING_RATE as BASELINE_LEARNING_RATE,
    PATH_DIM,
    RunRecord,
    SequenceSplit,
    VALUE_IDS,
    VOCAB_SIZE,
    _summarize_runs,
    _train_and_evaluate,
    make_dataset,
)
from experiments.synthetic.compositional_recall_utils import make_run_record
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from experiments.synthetic.recursive_signature3_tensorsketch import (
    CompressedSignature3State,
    RecursiveSignature3TensorSketch,
)
from kskbl import KSKBLConfig, KSKBLSequenceClassifier

RUN_SEEDS = (20261220, 20261221, 20261222)
SKETCH_DIMS = (8, 16, 32)
SKETCH_SEED_OFFSET = 300000
EMBEDDING_DIM = PATH_DIM
CLASS_COUNT = len(VALUE_IDS)
EPOCHS = BASELINE_EPOCHS
LEARNING_RATE = BASELINE_LEARNING_RATE


class E4AssociativeRecallClassifier(nn.Module):
    """Classify token sequences using a recursively sketched signature.

    Args:
        config: Vocabulary and classifier configuration. This experiment
            requires a depth-three signature and no clock channel.
        sketch_dim: Width of the projected third-level signature state.
        seed: Seed used to construct the fixed TensorSketch map.
    """

    def __init__(
        self,
        config: KSKBLConfig,
        sketch_dim: int,
        seed: int,
    ) -> None:
        super().__init__()
        if config.signature_depth != 3:
            raise ValueError("E4 requires signature_depth=3.")
        if config.append_clock:
            raise ValueError("E4 experiment requires append_clock=False.")

        self.config = config
        self.embedding = nn.Embedding(
            config.vocab_size,
            config.embedding_dim,
            padding_idx=config.padding_idx,
        )
        self.core = RecursiveSignature3TensorSketch(
            config.embedding_dim,
            sketch_dim,
            seed,
        )
        self.classifier = nn.Linear(self.core.feature_size, config.num_classes)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        """Return logits for each complete token sequence.

        Args:
            token_ids: Integer tensor with shape [batch, sequence_length].

        Returns:
            Logits with shape [batch, num_classes].

        Raises:
            ValueError: If token_ids has an invalid rank, length, or dtype.
        """
        if token_ids.ndim != 2:
            raise ValueError("token_ids must have rank two.")
        if token_ids.shape[0] <= 0 or token_ids.shape[1] <= 0:
            raise ValueError("batch size and sequence length must be positive.")
        if token_ids.dtype not in (torch.int32, torch.int64):
            raise ValueError("token_ids must use an integer dtype.")

        increments = self.embedding(token_ids)
        prefix_features, _ = cast(
            tuple[torch.Tensor, CompressedSignature3State],
            self.core(increments),
        )
        return cast(torch.Tensor, self.classifier(prefix_features[:, -1]))


def _make_config() -> KSKBLConfig:
    """Create the fixed task configuration shared by all conditions."""
    return KSKBLConfig(
        vocab_size=VOCAB_SIZE,
        embedding_dim=EMBEDDING_DIM,
        signature_depth=3,
        num_classes=CLASS_COUNT,
        padding_idx=0,
        append_clock=False,
    )


def _make_dense_model(seed: int) -> KSKBLSequenceClassifier:
    """Create the dense reference with a reproducible initialization."""
    torch.manual_seed(seed)
    return KSKBLSequenceClassifier(_make_config())


def _make_e4_model(
    seed: int,
    sketch_dim: int,
    reference_embedding: torch.Tensor,
) -> E4AssociativeRecallClassifier:
    """Create E4 with the same initial embedding as the dense reference."""
    torch.manual_seed(seed)
    model = E4AssociativeRecallClassifier(
        _make_config(),
        sketch_dim,
        seed + SKETCH_SEED_OFFSET + sketch_dim,
    )
    with torch.no_grad():
        model.embedding.weight.copy_(reference_embedding)
    return model


def _train_condition(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    feature_size: int,
) -> ConditionMetrics:
    """Fit one model under the shared full-batch training protocol."""
    return _train_and_evaluate(
        model,
        train_split,
        test_split,
        feature_size,
    )


def _source_hashes() -> dict[str, str]:
    """Hash the implementation, task generator, and model sources."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/state.py"),
        Path("kskbl/model.py"),
        Path("experiments/synthetic/associative_recall.py"),
        Path("experiments/synthetic/e4_trainable_associative_recall.py"),
        Path("experiments/synthetic/compositional_recall_utils.py"),
        Path("experiments/synthetic/recursive_signature3_tensorsketch.py"),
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


def _run_experiment() -> tuple[list[RunRecord], dict[str, object]]:
    """Train paired dense and E4 models on fresh task seeds."""
    runs: list[RunRecord] = []
    for seed in RUN_SEEDS:
        train_split, test_split = make_dataset(seed)
        dense_model = _make_dense_model(seed)
        initial_embedding = dense_model.embedding.weight.detach().clone()
        conditions: dict[str, ConditionMetrics] = {}
        conditions["signature_d3"] = _train_condition(
            dense_model,
            train_split,
            test_split,
            1 + EMBEDDING_DIM + EMBEDDING_DIM**2 + EMBEDDING_DIM**3,
        )

        for sketch_dim in SKETCH_DIMS:
            model = _make_e4_model(
                seed,
                sketch_dim,
                initial_embedding,
            )
            feature_size = 1 + EMBEDDING_DIM + EMBEDDING_DIM**2 + sketch_dim
            conditions[f"e4_r{sketch_dim}"] = _train_condition(
                model,
                train_split,
                test_split,
                feature_size,
            )

        runs.append(
            make_run_record(
                seed,
                train_split,
                test_split,
                conditions,
            )
        )

    state_widths = {
        "signature_d3": (
            1 + EMBEDDING_DIM + EMBEDDING_DIM**2 + EMBEDDING_DIM**3
        ),
        **{
            f"e4_r{sketch_dim}": (
                1 + EMBEDDING_DIM + EMBEDDING_DIM**2 + sketch_dim
            )
            for sketch_dim in SKETCH_DIMS
        },
    }
    summary = _summarize_runs(runs)
    details: dict[str, object] = {
        "summary": summary,
        "state_width_coordinates_per_sequence": state_widths,
        "trainable_parameter_counts": {
            "signature_d3": (
                VOCAB_SIZE * EMBEDDING_DIM
                + state_widths["signature_d3"] * CLASS_COUNT
                + CLASS_COUNT
            ),
            **{
                f"e4_r{sketch_dim}": (
                    VOCAB_SIZE * EMBEDDING_DIM
                    + state_widths[f"e4_r{sketch_dim}"] * CLASS_COUNT
                    + CLASS_COUNT
                )
                for sketch_dim in SKETCH_DIMS
            },
        },
    }
    return runs, details


def run_experiment() -> dict[str, object]:
    """Run the paired end-to-end task experiment on CPU."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs, details = _run_experiment()
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "e4_trainable_associative_recall",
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
            "Attributed TensorSketch signature-feature adaptation; no "
            "originality claim."
        ),
        "dataset": {
            "construction": (
                "Existing compositional recall task with fresh mapping "
                "seeds from the preregistered follow-up."
            ),
            "sequence_length": 10,
            "train_groups_per_seed": 1024,
            "test_groups_per_seed": 256,
            "examples_per_group": 4,
            "count_only_accuracy_reference": 0.25,
            "key_sets_disjoint_between_splits": True,
        },
        "training": {
            "seeds": list(RUN_SEEDS),
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch": True,
            "paired_initial_embeddings": True,
            "sketch_dims": list(SKETCH_DIMS),
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
            "parameter_budgets_matched": False,
        },
        "conditions": details,
        "runs": runs,
        "limitations": [
            "Three fresh synthetic seeds provide narrow evidence.",
            "Conditions are not parameter matched.",
            "No runtime, memory, or accelerator comparison is included.",
            "Results do not establish originality or broad generalization.",
        ],
    }


def main() -> None:
    """Run the task and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/e4_trainable_associative_recall.json"),
    )
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result = run_experiment()
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
