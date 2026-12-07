"""Checks for the attributed signature-feature sequence classifier."""

import torch

from kskbl import KSKBLConfig, KSKBLSequenceClassifier


def test_classifier_supports_variable_lengths_and_gradients() -> None:
    """Padded and unpadded execution produce trainable class logits."""
    model = KSKBLSequenceClassifier(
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
    loss = logits.square().mean()
    loss.backward()

    assert logits.shape == (2, 2)
    assert model.embedding.weight.grad is not None
    assert model.classifier.weight.grad is not None


def test_clock_augments_each_valid_token_increment() -> None:
    """Clock-enabled and clock-free models use the configured path width."""
    clocked = KSKBLSequenceClassifier(
        KSKBLConfig(5, 2, 2, 3, append_clock=True)
    )
    unclocked = KSKBLSequenceClassifier(
        KSKBLConfig(5, 2, 2, 3, append_clock=False)
    )

    assert clocked.core.path_dim == 3
    assert unclocked.core.path_dim == 2


def test_low_precision_classifier_uses_float32_core_and_logits() -> None:
    """Half-precision weights use FP32 signature recurrence and readout."""
    config = KSKBLConfig(5, 4, 2, 2, append_clock=False)
    token_ids = torch.tensor([[1, 2, 3], [3, 2, 1]])

    for dtype in (torch.float16, torch.bfloat16):
        model = KSKBLSequenceClassifier(config).to(dtype=dtype)
        logits = model(token_ids)
        assert logits.dtype == torch.float32
        logits.square().mean().backward()
        assert model.embedding.weight.grad is not None
        assert model.classifier.weight.grad is not None
        assert model.embedding.weight.grad.dtype == dtype
        assert model.classifier.weight.grad.dtype == dtype
        assert torch.isfinite(model.embedding.weight.grad).all()
        assert torch.isfinite(model.classifier.weight.grad).all()


def test_state_dict_round_trip_preserves_predictions() -> None:
    """Standard PyTorch parameter serialization preserves model outputs."""
    config = KSKBLConfig(5, 3, 2, 2)
    model = KSKBLSequenceClassifier(config)
    restored = KSKBLSequenceClassifier(config)
    token_ids = torch.tensor([[1, 2, 3], [3, 2, 1]])

    restored.load_state_dict(model.state_dict())
    with torch.inference_mode():
        expected = model(token_ids)
        actual = restored(token_ids)

    torch.testing.assert_close(actual, expected)


def test_config_rejects_invalid_dimensions() -> None:
    """Invalid model dimensions fail before module construction."""
    try:
        KSKBLConfig(5, 2, 0, 3)
    except ValueError as error:
        assert "signature_depth" in str(error)
    else:
        raise AssertionError("Expected invalid configuration to fail.")
