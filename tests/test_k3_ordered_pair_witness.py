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


def test_chunk_composition_and_collisions() -> None:
    """Checks chunk composition and two analytically indistinguishable inputs."""
    sequence = torch.tensor([[1.0, 2.0], [3.0, -1.0], [2.0, 4.0]])
    first, second = ordered_pair_state(sequence)
    left_first, left_second = ordered_pair_state(sequence[:1])
    right_first, right_second = ordered_pair_state(sequence[1:])
    composed = (
        left_second
        + right_second
        + torch.outer(left_first, right_first)
        - torch.outer(right_first, left_first)
    )
    torch.testing.assert_close(first, left_first + right_first)
    torch.testing.assert_close(second, composed)
    other = torch.tensor([[2.0, 0.0], [-2.0, 0.0]])
    baseline = torch.tensor([[1.0, 0.0], [-1.0, 0.0]])
    for left, right in zip(
        ordered_pair_state(other), ordered_pair_state(baseline)
    ):
        torch.testing.assert_close(left, right)


def test_empty_input_returns_detached_zero_state() -> None:
    """Documents the current empty-sequence autograd behavior."""
    first, second = ordered_pair_state(torch.empty(0, 2, requires_grad=True))
    torch.testing.assert_close(first, torch.zeros(2))
    torch.testing.assert_close(second, torch.zeros(2, 2))
    assert not first.requires_grad and not second.requires_grad
