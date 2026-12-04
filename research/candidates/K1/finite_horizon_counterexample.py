"""Exact counterexample for finite-horizon predictive-state closure.

This module is a mathematical diagnostic for a rejected research candidate.
It is not part of the KSKBL runtime or an algorithm proposal.
"""

from __future__ import annotations

import json

import torch


def future_pair_law(context: int) -> torch.Tensor:
    """Returns a joint law for the next two binary observations.

    The row index is the first observation and the column index is the second.
    Both contexts have the same first-observation marginal and different
    conditional continuation laws.

    Args:
        context: Either 0 for equal observations or 1 for opposite observations.

    Returns:
        A float64 tensor with shape [2, 2] whose entries sum to one.

    Raises:
        ValueError: If context is not 0 or 1.
    """
    if context == 0:
        return torch.tensor(
            [[0.5, 0.0], [0.0, 0.5]],
            dtype=torch.float64,
        )
    if context == 1:
        return torch.tensor(
            [[0.0, 0.5], [0.5, 0.0]],
            dtype=torch.float64,
        )
    raise ValueError("context must be 0 or 1")


def one_step_delta_kernel_embedding(context: int) -> torch.Tensor:
    """Returns the one-step mean embedding under the binary delta kernel.

    On the finite domain {0, 1}, the delta kernel k(a, b) = 1[a = b] has an
    identity Gram matrix and is characteristic. Its feature mean is the
    probability vector of the next observation.

    Args:
        context: Context identifier accepted by future_pair_law().

    Returns:
        A probability vector with shape [2].
    """
    return future_pair_law(context).sum(dim=1)


def continuation_after_first(
    context: int,
    first_observation: int,
) -> torch.Tensor:
    """Returns the conditional distribution of the second observation.

    Args:
        context: Context identifier accepted by future_pair_law().
        first_observation: Observed first symbol, either 0 or 1.

    Returns:
        A probability vector with shape [2].

    Raises:
        ValueError: If first_observation is not in {0, 1}, or has zero
            probability under the selected context.
    """
    if first_observation not in (0, 1):
        raise ValueError("first_observation must be 0 or 1")

    joint_law = future_pair_law(context)
    row = joint_law[first_observation]
    row_probability = row.sum()
    if row_probability.item() == 0.0:
        raise ValueError("first_observation has zero probability")
    return row / row_probability


def counterexample_report() -> dict[str, list[float] | bool]:
    """Builds a deterministic report for the closure counterexample."""
    first_embedding_0 = one_step_delta_kernel_embedding(0)
    first_embedding_1 = one_step_delta_kernel_embedding(1)
    continuation_0 = continuation_after_first(0, 0)
    continuation_1 = continuation_after_first(1, 0)

    return {
        "one_step_embeddings_equal": torch.equal(
            first_embedding_0,
            first_embedding_1,
        ),
        "context_0_embedding": first_embedding_0.tolist(),
        "context_1_embedding": first_embedding_1.tolist(),
        "continuation_after_zero_context_0": continuation_0.tolist(),
        "continuation_after_zero_context_1": continuation_1.tolist(),
        "continuations_differ": not torch.equal(
            continuation_0,
            continuation_1,
        ),
    }


if __name__ == "__main__":
    print(json.dumps(counterexample_report(), indent=2))
