"""Model tests for the attributed selective TensorSketch classifier."""

import pytest
import torch

from kskbl import (
    KSKBLConfig,
    SelectiveTensorSketchSequenceClassifier,
)


def test_classifier_supports_lengths_and_gradients() -> None:
    """Variable-length token batches produce differentiable logits."""
    model = SelectiveTensorSketchSequenceClassifier(
        KSKBLConfig(6, 3, 2, 2, padding_idx=0),
        sketch_dim=8,
        seed=21,
    )
    token_ids = torch.tensor([[1, 2, 3], [4, 5, 0]])
    lengths = torch.tensor([3, 2])

    logits = model(token_ids, lengths)
    logits.square().mean().backward()

    assert logits.shape == (2, 2)
    assert model.embedding.weight.grad is not None
    assert model.classifier.weight.grad is not None


def test_classifier_feature_width_tracks_sketch_dimension() -> None:
    """Only the projected symmetric block grows with sketch_dim."""
    config = KSKBLConfig(5, 4, 2, 3)
    model = SelectiveTensorSketchSequenceClassifier(
        config,
        sketch_dim=11,
    )

    assert model.core.feature_size == 1 + 5 + 10 + 11


def test_classifier_rejects_non_step_two_depth() -> None:
    """The selective decomposition is defined for depth two only."""
    with pytest.raises(ValueError, match="depth 2"):
        SelectiveTensorSketchSequenceClassifier(
            KSKBLConfig(5, 3, 3, 2),
            sketch_dim=8,
        )
