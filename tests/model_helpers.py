"""Shared factories and checkpoint helpers for classifier tests."""

from __future__ import annotations

import io

import torch
from torch import nn

from kskbl.config import KSKBLConfig
from kskbl.model import (
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)


def create_classifier(model_name: str) -> nn.Module:
    """Create a small attributed classifier with a reproducible sketch map."""
    config = KSKBLConfig(
        vocab_size=8,
        embedding_dim=2,
        signature_depth=2,
        num_classes=2,
        padding_idx=0,
    )
    if model_name == "signature":
        return KSKBLSequenceClassifier(config)
    if model_name == "log_signature":
        return LogSignatureSequenceClassifier(config)
    if model_name == "selective_tensor_sketch":
        return SelectiveTensorSketchSequenceClassifier(
            config,
            sketch_dim=8,
            seed=19,
        )
    raise ValueError(f"Unknown model: {model_name}")


def assert_classifier_state_dict_round_trip(
    model_name: str,
    model: nn.Module,
    token_ids: torch.Tensor,
    lengths: torch.Tensor,
    device: torch.device,
) -> None:
    """Check that saved weights and persistent buffers restore predictions."""
    model = model.to(device).eval()
    token_ids = token_ids.to(device)
    lengths = lengths.to(device)
    with torch.no_grad():
        expected = model(token_ids, lengths)

    checkpoint = io.BytesIO()
    torch.save(model.state_dict(), checkpoint)
    checkpoint.seek(0)
    restored = create_classifier(model_name).to(device).eval()
    restored.load_state_dict(
        torch.load(checkpoint, map_location=device, weights_only=True)
    )
    with torch.no_grad():
        actual = restored(token_ids, lengths)
    torch.testing.assert_close(actual, expected, rtol=0, atol=0)
