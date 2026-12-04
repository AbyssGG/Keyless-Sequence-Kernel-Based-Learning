"""Isolated ordered-pair diagnostic; not a KSKBL core implementation."""

import torch


def ordered_pair_state(
    inputs: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Computes first-order and antisymmetric second-order prefix features.

    Args:
        inputs: Floating tensor of shape [length, features].

    Returns:
        A tuple of the feature sum [features] and antisymmetric matrix
        [features, features]. Both remain on the input device. For nonempty
        inputs, both support automatic differentiation; empty inputs return
        detached zero tensors.

    Raises:
        ValueError: If inputs is not a rank-two floating tensor.
    """
    if inputs.ndim != 2 or not inputs.is_floating_point():
        raise ValueError("inputs must be a rank-two floating tensor")
    size = inputs.shape[1]
    first = inputs.new_zeros(size)
    second = inputs.new_zeros((size, size))
    for value in inputs.unbind(0):
        second = second + torch.outer(first, value) - torch.outer(value, first)
        first = first + value
    return first, second
