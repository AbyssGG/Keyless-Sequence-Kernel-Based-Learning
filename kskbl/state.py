"""State containers for causal sequence-feature models."""

from __future__ import annotations

from dataclasses import dataclass

import torch


@dataclass(frozen=True)
class KSKBLState:
    """A truncated signature state, stored one tensor per level.

    Attributes:
        levels: Tensors with shapes [batch, path_dim**level]. Level zero
            contains ones. Higher levels contain ordered iterated-integral
            features for the processed prefix.
    """

    levels: tuple[torch.Tensor, ...]


@dataclass(frozen=True)
class LogSignatureState:
    """A step-two log-signature in first-level and Lie-area coordinates.

    Attributes:
        first_level: Tensor with shape [batch, path_dim].
        second_level: Tensor with shape [batch, path_dim * (path_dim - 1) / 2],
            containing coefficients for basis elements [e_i, e_j], i < j.
    """

    first_level: torch.Tensor
    second_level: torch.Tensor
