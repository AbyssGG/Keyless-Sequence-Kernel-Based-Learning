"""Checks for the attributed log-signature sequence classifier."""

# Parallel tests intentionally compare the two classifier variants.
# pylint: disable=duplicate-code

import pytest
import torch

from kskbl import (
    KSKBLConfig,
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
)


def test_log_signature_classifier_supports_lengths_and_gradients() -> None:
    """Variable-length batches produce trainable class logits."""
    model = LogSignatureSequenceClassifier(
        KSKBLConfig(
            vocab_size=6,
            embedding_dim=3,
            signature_depth=2,
            num_classes=2,
            padding_idx=0,
        )
    )
    token_ids = torch.tensor([[1, 2, 3], [4, 5, 0]])
    lengths = torch.tensor([3, 2])

    logits = model(token_ids, lengths)
    logits.square().mean().backward()

    assert logits.shape == (2, 2)
    assert model.embedding.weight.grad is not None
    assert model.classifier.weight.grad is not None


def test_log_signature_features_reduce_width_and_parameter_count() -> None:
    """The depth-two Lie coordinates remove redundant tensor coordinates."""
    config = KSKBLConfig(
        vocab_size=3,
        embedding_dim=3,
        signature_depth=2,
        num_classes=2,
        append_clock=True,
    )
    signature_model = KSKBLSequenceClassifier(config)
    log_signature_model = LogSignatureSequenceClassifier(config)
    signature_parameters = sum(
        parameter.numel() for parameter in signature_model.parameters()
    )
    log_signature_parameters = sum(
        parameter.numel() for parameter in log_signature_model.parameters()
    )

    assert signature_model.core.feature_size == 21
    assert log_signature_model.core.feature_size == 11
    assert log_signature_parameters < signature_parameters


def test_log_signature_classifier_rejects_other_depths() -> None:
    """This reference variant implements only depth-two BCH coordinates."""
    with pytest.raises(ValueError, match="depth 2"):
        LogSignatureSequenceClassifier(
            KSKBLConfig(
                vocab_size=5,
                embedding_dim=3,
                signature_depth=3,
                num_classes=2,
            )
        )
