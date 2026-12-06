"""Tests for the Phase 8 comparative models and masking behavior."""

from __future__ import annotations

import torch

from experiments.synthetic.phase8_comparative_evaluation import (
    CausalTransformerClassifier,
    GRUSequenceClassifier,
    _make_models,
)


def test_all_comparison_models_have_the_expected_parameter_budgets() -> None:
    """The compact comparison models remain in a similar size range."""
    models = _make_models(seed=41)
    parameter_counts = {
        name: sum(parameter.numel() for parameter in model.parameters())
        for name, model in models.items()
    }

    assert parameter_counts == {
        "signature": 43,
        "log_signature": 31,
        "e2_r4": 39,
        "e2_r8": 47,
        "gru": 52,
        "causal_transformer": 44,
    }

    buffer_bytes = {
        name: sum(
            buffer.numel() * buffer.element_size() for buffer in model.buffers()
        )
        for name, model in models.items()
    }
    assert buffer_bytes == {
        "signature": 0,
        "log_signature": 48,
        "e2_r4": 120,
        "e2_r8": 120,
        "gru": 0,
        "causal_transformer": 192,
    }


def test_gru_and_transformer_support_padded_variable_lengths() -> None:
    """Each baseline returns finite logits for a batch with padding."""
    token_ids = torch.tensor(
        [[1, 3, 2, 0, 0], [2, 4, 1, 3, 0]],
        dtype=torch.long,
    )
    lengths = torch.tensor([3, 4], dtype=torch.long)

    for model in (GRUSequenceClassifier(), CausalTransformerClassifier()):
        logits = model(token_ids, lengths)

        assert logits.shape == (2, 2)
        assert torch.isfinite(logits).all()


def test_transformer_output_is_invariant_to_trailing_padding() -> None:
    """Padding beyond the declared length cannot change the readout."""
    torch.manual_seed(42)
    model = CausalTransformerClassifier().eval()
    short_tokens = torch.tensor([[1, 3, 2, 0, 0]], dtype=torch.long)
    long_tokens = torch.tensor([[1, 3, 2, 0, 0, 0, 0, 0]], dtype=torch.long)
    lengths = torch.tensor([3], dtype=torch.long)

    with torch.inference_mode():
        short_logits = model(short_tokens, lengths)
        long_logits = model(long_tokens, lengths)

    torch.testing.assert_close(short_logits, long_logits, atol=1e-6, rtol=1e-6)


def test_transformer_readout_is_invariant_to_future_tokens() -> None:
    """Causal masking prevents later tokens from changing an earlier readout."""
    torch.manual_seed(43)
    model = CausalTransformerClassifier().eval()
    first_future = torch.tensor([[1, 3, 2, 4, 4]], dtype=torch.long)
    second_future = torch.tensor([[1, 3, 2, 3, 1]], dtype=torch.long)
    prefix_length = torch.tensor([3], dtype=torch.long)

    with torch.inference_mode():
        first_logits = model(first_future, prefix_length)
        second_logits = model(second_future, prefix_length)

    torch.testing.assert_close(
        first_logits, second_logits, atol=1e-6, rtol=1e-6
    )
