"""Checks mathematical properties of the rejected K3 diagnostic."""

import torch

from research.candidates.K3.ordered_pair_witness import ordered_pair_state


def test_order_separation_and_antisymmetry() -> None:
    """Reversing orthogonal tokens changes the second-order state."""
    sequence = torch.eye(2, dtype=torch.float64)
    first, second = ordered_pair_state(sequence)
    reverse_first, reverse_second = ordered_pair_state(sequence.flip(0))
    torch.testing.assert_close(first, reverse_first)
    torch.testing.assert_close(second, -reverse_second)
    torch.testing.assert_close(second, -second.T)
    assert second[0, 1].item() == 1.0


def test_direct_pair_sum_and_gradient() -> None:
    """Matches a direct pair enumeration and its input derivatives."""
    sequence = torch.tensor(
        [[1.0, 2.0], [3.0, -1.0], [2.0, 4.0]], requires_grad=True
    )
    _, state = ordered_pair_state(sequence)
    direct = sum(
        torch.outer(sequence[i], sequence[j])
        - torch.outer(sequence[j], sequence[i])
        for i in range(3)
        for j in range(i + 1, 3)
    )
    torch.testing.assert_close(state, direct)
    actual_grad = torch.autograd.grad(state[0, 1], sequence, retain_graph=True)[
        0
    ]
    expected_grad = torch.autograd.grad(direct[0, 1], sequence)[0]
    torch.testing.assert_close(actual_grad, expected_grad)
