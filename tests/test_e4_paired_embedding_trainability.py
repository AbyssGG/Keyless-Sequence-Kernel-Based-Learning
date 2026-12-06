"""Tests for the paired E4 embedding-trainability experiment."""

from __future__ import annotations

from typing import cast

import torch
from kskbl import KSKBLSequenceClassifier

from experiments.synthetic.e4_paired_embedding_trainability import (
    _make_paired_models,
)
from experiments.synthetic.e4_trainable_associative_recall import (
    E4AssociativeRecallClassifier,
)


def test_paired_models_share_initialization_and_only_freeze_embeddings() -> (
    None
):
    """Each paired condition differs only in embedding trainability."""
    models = _make_paired_models(seed=39)
    dense_trainable = cast(
        KSKBLSequenceClassifier,
        models["signature_d3_trainable"],
    )
    dense_frozen = cast(
        KSKBLSequenceClassifier,
        models["signature_d3_frozen"],
    )
    e4_trainable = models["e4_r32_trainable"]
    assert isinstance(e4_trainable, E4AssociativeRecallClassifier)
    e4_frozen = models["e4_r32_frozen"]
    assert isinstance(e4_frozen, E4AssociativeRecallClassifier)

    for trainable, frozen in (
        (dense_trainable, dense_frozen),
        (e4_trainable, e4_frozen),
    ):
        assert trainable.state_dict().keys() == frozen.state_dict().keys()
        for name, trainable_value in trainable.state_dict().items():
            torch.testing.assert_close(
                trainable_value,
                frozen.state_dict()[name],
            )

        assert trainable.embedding.weight.requires_grad
        assert not frozen.embedding.weight.requires_grad
        assert all(
            parameter.requires_grad
            for name, parameter in frozen.named_parameters()
            if not name.startswith("embedding.")
        )

    torch.testing.assert_close(
        dense_trainable.embedding.weight,
        e4_trainable.embedding.weight,
    )
