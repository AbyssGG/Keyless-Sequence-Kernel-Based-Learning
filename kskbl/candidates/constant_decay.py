"""Diagnostic constant-decay recurrence; not an accepted KSKBL core."""

from __future__ import annotations

import math

import torch
from torch import nn


class ConstantDecayFilter(nn.Module):
    """Apply a learned diagonal, constant-decay state recurrence.

    This module implements a known first-order linear time-invariant
    state-space model and is retained only as a diagnostic baseline.

    Args:
        hidden_size: Feature width D.
        initial_decay: Initial value for each channel's decay, strictly between
            zero and one.

    Inputs and outputs use shape [batch, length, hidden_size]. The carried
    state has shape [batch, hidden_size]. Inputs and module parameters must be
    on the same device. Floating-point input types are supported.
    """

    def __init__(
        self,
        hidden_size: int,
        initial_decay: float = 0.5,
    ) -> None:
        super().__init__()
        if hidden_size <= 0:
            raise ValueError("hidden_size must be positive.")
        if not 0.0 < initial_decay < 1.0:
            raise ValueError("initial_decay must be between zero and one.")

        initial_logit = math.log(initial_decay / (1.0 - initial_decay))
        self.hidden_size = hidden_size
        self.decay_logit = nn.Parameter(
            torch.full((hidden_size,), initial_logit)
        )

    @property
    def decay(self) -> torch.Tensor:
        """Return the per-channel decay values in the open unit interval."""
        return torch.sigmoid(self.decay_logit)

    def init_state(
        self,
        batch_size: int,
        *,
        device: torch.device | str | None = None,
        dtype: torch.dtype | None = None,
    ) -> torch.Tensor:
        """Create a zero state for a new sequence.

        Args:
            batch_size: Number of independent sequences in the batch.
            device: Device for the state. Defaults to the parameter device.
            dtype: Floating-point dtype. Defaults to the parameter dtype.

        Returns:
            A zero tensor with shape [batch_size, hidden_size].

        Raises:
            ValueError: If batch_size is not positive or dtype is not floating
                point.
        """
        if batch_size <= 0:
            raise ValueError("batch_size must be positive.")
        state_device = self.decay_logit.device if device is None else device
        state_dtype = self.decay_logit.dtype if dtype is None else dtype
        if not torch.empty((), dtype=state_dtype).is_floating_point():
            raise ValueError("dtype must be floating-point.")
        return torch.zeros(
            batch_size,
            self.hidden_size,
            device=state_device,
            dtype=state_dtype,
        )

    def step(
        self,
        inputs: torch.Tensor,
        state: torch.Tensor,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        """Process one token and return its output and next state.

        Args:
            inputs: Token tensor with shape [batch, hidden_size].
            state: Previous state with the same shape, device, and dtype.

        Returns:
            A pair of tensors (output, next_state), both shaped
            [batch, hidden_size]. The output equals the next state.

        Raises:
            ValueError: If dimensions, device, or dtype are incompatible.
        """
        self._validate_token(inputs)
        if state.shape != inputs.shape:
            raise ValueError("state must have the same shape as inputs.")
        if state.device != inputs.device:
            raise ValueError("state and inputs must use the same device.")
        if state.dtype != inputs.dtype:
            raise ValueError("state and inputs must use the same dtype.")

        decay = self.decay.to(dtype=inputs.dtype)
        next_state = decay * state + inputs
        return next_state, next_state

    def forward(
        self,
        inputs: torch.Tensor,
        state: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        """Process a causal sequence using the reference recurrence.

        Args:
            inputs: Floating-point tensor with shape
                [batch, length, hidden_size].
            state: Optional initial state shaped [batch, hidden_size]. When
                omitted, a zero state is used.

        Returns:
            A pair containing outputs shaped [batch, length, hidden_size] and
            the final state shaped [batch, hidden_size]. Outputs are
            differentiable with respect to inputs and decay parameters.

        Raises:
            ValueError: If dimensions, device, or dtype are incompatible.
        """
        if inputs.ndim != 3:
            raise ValueError("inputs must have shape [batch, length, hidden].")
        if inputs.shape[2] != self.hidden_size:
            raise ValueError("input hidden width does not match hidden_size.")
        if not inputs.is_floating_point():
            raise ValueError("inputs must use a floating-point dtype.")
        if inputs.device != self.decay_logit.device:
            raise ValueError(
                "inputs and module parameters must share a device."
            )

        if state is None:
            state = self.init_state(
                inputs.shape[0],
                device=inputs.device,
                dtype=inputs.dtype,
            )
        else:
            self._validate_token(state)
            if state.shape[0] != inputs.shape[0]:
                raise ValueError("state batch size does not match inputs.")
            if state.dtype != inputs.dtype:
                raise ValueError("state and inputs must use the same dtype.")

        if inputs.shape[1] == 0:
            return inputs.new_empty(inputs.shape), state

        outputs = []
        for token in inputs.unbind(dim=1):
            state, output = self.step(token, state)
            outputs.append(output)
        return torch.stack(outputs, dim=1), state

    def forward_chunk(
        self,
        inputs: torch.Tensor,
        state: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        """Process a chunk and return the state for the following chunk.

        Args:
            inputs: Chunk tensor with shape [batch, length, hidden_size].
            state: Optional state from the preceding chunk.

        Returns:
            The chunk outputs and final state, with the same shapes and
            semantics as forward().
        """
        return self.forward(inputs, state)

    def _validate_token(self, inputs: torch.Tensor) -> None:
        """Validate a token or state tensor against this module."""
        if inputs.ndim != 2:
            raise ValueError("token and state tensors must have rank two.")
        if inputs.shape[1] != self.hidden_size:
            raise ValueError("input hidden width does not match hidden_size.")
        if not inputs.is_floating_point():
            raise ValueError("inputs must use a floating-point dtype.")
        if inputs.device != self.decay_logit.device:
            raise ValueError(
                "inputs and module parameters must share a device."
            )
