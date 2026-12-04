"""Tests for the rejected K1 finite-horizon-state counterexample."""

from __future__ import annotations

import pytest
import torch

from research.candidates.K1.finite_horizon_counterexample import (
    continuation_after_first,
    future_pair_law,
    one_step_delta_kernel_embedding,
)


def test_contexts_have_the_same_one_step_predictive_embedding() -> None:
    """The characteristic delta-kernel embeddings agree exactly."""
    context_0 = one_step_delta_kernel_embedding(0)
    context_1 = one_step_delta_kernel_embedding(1)

    torch.testing.assert_close(
        context_0,
        torch.tensor([0.5, 0.5], dtype=torch.float64),
    )
    torch.testing.assert_close(context_0, context_1)


def test_observation_reveals_different_continuation_distributions() -> None:
    """A shared one-step state and observation do not determine continuation."""
    continuation_0 = continuation_after_first(0, 0)
    continuation_1 = continuation_after_first(1, 0)

    torch.testing.assert_close(
        continuation_0,
        torch.tensor([1.0, 0.0], dtype=torch.float64),
    )
    torch.testing.assert_close(
        continuation_1,
        torch.tensor([0.0, 1.0], dtype=torch.float64),
    )
    assert not torch.equal(continuation_0, continuation_1)


def test_future_pair_laws_are_normalized() -> None:
    """Both contexts define valid probability distributions."""
    for context in (0, 1):
        law = future_pair_law(context)
        assert law.shape == (2, 2)
        assert torch.all(law >= 0.0)
        torch.testing.assert_close(
            law.sum(),
            torch.tensor(1.0, dtype=torch.float64),
        )


@pytest.mark.parametrize(
    ("context", "first_observation"),
    [(2, 0), (0, 2)],
)
def test_invalid_context_or_observation_is_rejected(
    context: int,
    first_observation: int,
) -> None:
    """Invalid diagnostic inputs raise clear errors."""
    with pytest.raises(ValueError):
        continuation_after_first(context, first_observation)
