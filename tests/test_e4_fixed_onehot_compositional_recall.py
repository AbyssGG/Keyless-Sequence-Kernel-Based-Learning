"""Tests for fixed-one-hot E4 compositional-recall features."""

from __future__ import annotations

import torch
from torch import nn

from experiments.synthetic.associative_recall import make_dataset
from experiments.synthetic.e4_fixed_onehot_compositional_recall import (
    FIXED_PATH_DIM,
    VOCAB_SIZE,
    extract_final_features,
    make_one_hot_lift,
)
from experiments.synthetic.signature_level3_countsketch import ReadoutOnly
from kskbl.core import TruncatedSignatureCore


def test_one_hot_lift_has_zero_padding_and_orthogonal_token_rows() -> None:
    """All task symbols should map to distinct unit basis vectors."""
    embedding = make_one_hot_lift()

    assert embedding.shape == (VOCAB_SIZE, FIXED_PATH_DIM)
    torch.testing.assert_close(embedding[0], torch.zeros(FIXED_PATH_DIM))
    torch.testing.assert_close(
        embedding[1:] @ embedding[1:].T,
        torch.eye(FIXED_PATH_DIM),
    )


def test_compositional_groups_preserve_counts_and_cover_all_labels() -> None:
    """Each quartet should be indistinguishable from token counts alone."""
    train_split, _ = make_dataset(20261223)
    first_group_tokens = train_split.tokens[:4]
    first_group_labels = train_split.labels[:4]
    counts = torch.stack(
        [
            torch.bincount(row, minlength=VOCAB_SIZE)
            for row in first_group_tokens
        ]
    )

    torch.testing.assert_close(counts, counts[0].expand_as(counts))
    torch.testing.assert_close(
        first_group_labels.sort().values, torch.arange(4)
    )


def test_batched_dense_features_have_expected_width_and_support_readout() -> (
    None
):
    """Batched extraction should return finite final-prefix features."""
    embedding = make_one_hot_lift()
    token_ids = torch.tensor(
        [
            [1, 17, 2, 18, 3, 19, 4, 20, 21, 1],
            [5, 17, 6, 18, 7, 19, 8, 20, 21, 5],
        ],
        dtype=torch.long,
    )
    features = extract_final_features(
        TruncatedSignatureCore(FIXED_PATH_DIM, depth=3),
        token_ids,
        embedding,
    )
    readout = ReadoutOnly(features.shape[-1])
    labels = torch.tensor([0, 1])
    loss = nn.CrossEntropyLoss()(readout(features), labels)
    loss.backward()

    assert features.shape == (2, 1 + 21 + 21**2 + 21**3)
    assert torch.isfinite(features).all()
    assert readout.classifier.weight.grad is not None
    assert torch.isfinite(readout.classifier.weight.grad).all()
