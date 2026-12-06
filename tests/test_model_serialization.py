"""Checkpoint round-trip tests for attributed sequence classifiers."""

from __future__ import annotations

import pytest
import torch

from tests.model_helpers import (
    assert_classifier_state_dict_round_trip,
    create_classifier,
)

DEVICES = ["cpu"] + (["cuda"] if torch.cuda.is_available() else [])


@pytest.mark.parametrize("device_name", DEVICES)
@pytest.mark.parametrize(
    "model_name", ["signature", "log_signature", "selective_tensor_sketch"]
)
def test_classifier_state_dict_round_trip_preserves_predictions(
    model_name: str,
    device_name: str,
) -> None:
    """Verify checkpoints preserve predictions on each available device."""
    torch.manual_seed(89)
    model = create_classifier(model_name)
    token_ids = torch.tensor([[1, 2, 3], [4, 5, 0]], dtype=torch.long)
    lengths = torch.tensor([3, 2], dtype=torch.long)
    assert_classifier_state_dict_round_trip(
        model_name,
        model,
        token_ids,
        lengths,
        torch.device(device_name),
    )
