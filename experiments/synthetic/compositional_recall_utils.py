"""Shared experiment helpers for compositional associative recall."""

from __future__ import annotations

import torch

from experiments.synthetic.associative_recall import (
    ConditionMetrics,
    RunRecord,
    SequenceSplit,
)
from experiments.synthetic.associative_recall_one_hot import (
    ReadoutData,
    _fit_readout_condition,
)
from experiments.synthetic.signature_level3_countsketch import ReadoutOnly


def make_run_record(
    seed: int,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    conditions: dict[str, ConditionMetrics],
) -> RunRecord:
    """Build one per-seed record for the compositional recall task."""
    return {
        "seed": seed,
        "train_examples": int(train_split.tokens.shape[0]),
        "test_examples": int(test_split.tokens.shape[0]),
        "train_groups": len(train_split.key_sets),
        "test_groups": len(test_split.key_sets),
        "conditions": conditions,
    }


def train_fixed_feature_readout(
    train_features: torch.Tensor,
    train_labels: torch.Tensor,
    test_features: torch.Tensor,
    test_labels: torch.Tensor,
    seed: int,
) -> ConditionMetrics:
    """Fit the shared linear readout on one frozen feature map."""
    model = ReadoutOnly(train_features.shape[-1])
    return _fit_readout_condition(
        model,
        ReadoutData(
            train_features=train_features,
            train_labels=train_labels,
            test_features=test_features,
            test_labels=test_labels,
        ),
        seed,
    )
