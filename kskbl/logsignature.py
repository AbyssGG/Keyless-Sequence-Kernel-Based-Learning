"""Causal step-two log-signature features in a compact Lie basis."""

from __future__ import annotations

# This core mirrors the signature reference API for direct paired evaluation.
# pylint: disable=duplicate-code

import torch
from torch import nn

from kskbl.state import LogSignatureState


class LogSignatureCore(nn.Module):
    """Update a step-two log-signature without token-addressed retrieval.

    The update is the depth-two Baker–Campbell–Hausdorff product for
    piecewise-linear path increments. It is an attributed implementation of
    an established log-signature representation, not a new algorithm.

    Args:
        path_dim: Dimension of each path increment.
    """

    pair_indices: torch.Tensor

    def __init__(self, path_dim: int) -> None:
        super().__init__()
        if path_dim <= 0:
            raise ValueError("path_dim must be positive.")

        self.path_dim = path_dim
        self.second_level_size = path_dim * (path_dim - 1) // 2
        self.feature_size = 1 + path_dim + self.second_level_size
        self.register_buffer(
            "pair_indices",
            torch.triu_indices(path_dim, path_dim, offset=1),
            persistent=False,
        )

    def init_state(
        self,
        batch_size: int,
        *,
        device: torch.device | str | None = None,
        dtype: torch.dtype | None = None,
    ) -> LogSignatureState:
        """Create the identity path state for each batch element.

        Args:
            batch_size: Number of independent paths.
            device: Device for the state. Defaults to CPU.
            dtype: Floating-point dtype. Defaults to PyTorch's default dtype.

        Returns:
            A zero first-level and second-level log-signature state.

        Raises:
            ValueError: If batch_size is not positive or dtype is not floating
                point.
        """
        if batch_size <= 0:
            raise ValueError("batch_size must be positive.")

        state_dtype = torch.get_default_dtype() if dtype is None else dtype
        if not torch.empty((), dtype=state_dtype).is_floating_point():
            raise ValueError("dtype must be floating-point.")

        return LogSignatureState(
            first_level=torch.zeros(
                batch_size,
                self.path_dim,
                device=device,
                dtype=state_dtype,
            ),
            second_level=torch.zeros(
                batch_size,
                self.second_level_size,
                device=device,
                dtype=state_dtype,
            ),
        )

    def step(
        self,
        increment: torch.Tensor,
        state: LogSignatureState,
    ) -> tuple[torch.Tensor, LogSignatureState]:
        """Append one straight-line path segment.

        Args:
            increment: Floating-point tensor with shape [batch, path_dim].
            state: Log-signature state for the same batch, device, and dtype.

        Returns:
            The updated explicit feature and log-signature state.

        Raises:
            ValueError: If input or state shapes, devices, or dtypes do not
                match this core.
        """
        self._validate_increment(increment)
        self._validate_state(state, increment.shape[0], increment)

        area_increment = 0.5 * self._wedge(state.first_level, increment)
        next_state = LogSignatureState(
            first_level=state.first_level + increment,
            second_level=state.second_level + area_increment,
        )
        return self.features(next_state), next_state

    def forward(
        self,
        increments: torch.Tensor,
        state: LogSignatureState | None = None,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, LogSignatureState]:
        """Process a causal batch of path increments.

        Args:
            increments: Floating-point tensor with shape
                [batch, length, path_dim].
            state: Optional state for the prefix preceding this chunk.
            mask: Optional Boolean tensor [batch, length]. False entries
                leave the corresponding path state unchanged.

        Returns:
            Prefix features [batch, length, feature_size] and final state.

        Raises:
            ValueError: If tensor ranks, dimensions, devices, dtypes, or mask
                type are incompatible.
        """
        if increments.ndim != 3:
            raise ValueError("increments must have rank three.")
        if increments.shape[0] <= 0:
            raise ValueError("batch size must be positive.")
        if increments.shape[2] != self.path_dim:
            raise ValueError("increment width does not match path_dim.")
        if not increments.is_floating_point():
            raise ValueError("increments must use a floating-point dtype.")

        batch_size, length, _ = increments.shape
        if state is None:
            state = self.init_state(
                batch_size,
                device=increments.device,
                dtype=increments.dtype,
            )
        self._validate_state(state, batch_size, increments)

        if mask is not None:
            if mask.shape != (batch_size, length):
                raise ValueError("mask must have shape [batch, length].")
            if mask.dtype != torch.bool:
                raise ValueError("mask must use Boolean dtype.")
            if mask.device != increments.device:
                raise ValueError("mask and increments must share a device.")

        prefix_features = []
        for position, increment in enumerate(increments.unbind(dim=1)):
            if mask is not None:
                increment = torch.where(
                    mask[:, position].unsqueeze(-1),
                    increment,
                    torch.zeros_like(increment),
                )
            features, state = self.step(increment, state)
            prefix_features.append(features)

        if not prefix_features:
            empty = increments.new_empty(batch_size, 0, self.feature_size)
            return empty, state
        return torch.stack(prefix_features, dim=1), state

    def forward_chunk(
        self,
        increments: torch.Tensor,
        state: LogSignatureState,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, LogSignatureState]:
        """Process a chunk and return the state for the next chunk."""
        return self.forward(increments, state, mask)

    def combine(
        self,
        left: LogSignatureState,
        right: LogSignatureState,
    ) -> LogSignatureState:
        """Combine log-signatures for two consecutive path chunks.

        Args:
            left: Log-signature state for the earlier chunk.
            right: Log-signature state for the later chunk.

        Returns:
            The log-signature state of the concatenated path.

        Raises:
            ValueError: If the states have incompatible shapes, devices,
                dtypes, or batch sizes.
        """
        self._validate_state(
            left,
            left.first_level.shape[0],
            left.first_level,
        )
        self._validate_state(
            right,
            right.first_level.shape[0],
            right.first_level,
        )
        if left.first_level.shape[0] != right.first_level.shape[0]:
            raise ValueError("states must have the same batch size.")
        if left.first_level.device != right.first_level.device:
            raise ValueError("states must use the same device.")
        if left.first_level.dtype != right.first_level.dtype:
            raise ValueError("states must use the same dtype.")

        return LogSignatureState(
            first_level=left.first_level + right.first_level,
            second_level=(
                left.second_level
                + right.second_level
                + 0.5 * self._wedge(left.first_level, right.first_level)
            ),
        )

    def features(self, state: LogSignatureState) -> torch.Tensor:
        """Flatten a log-signature state into an explicit kernel feature."""
        self._validate_state(
            state,
            state.first_level.shape[0],
            state.first_level,
        )
        constant = state.first_level.new_ones(
            state.first_level.shape[0],
            1,
        )
        return torch.cat(
            (constant, state.first_level, state.second_level),
            dim=-1,
        )

    def _wedge(
        self,
        left: torch.Tensor,
        right: torch.Tensor,
    ) -> torch.Tensor:
        """Return coefficients of the Lie bracket [left, right]."""
        if self.second_level_size == 0:
            return left.new_empty(left.shape[0], 0)

        pair_indices = self.pair_indices
        if pair_indices.device != left.device:
            pair_indices = pair_indices.to(device=left.device)
        left_indices, right_indices = pair_indices
        return (
            left[:, left_indices] * right[:, right_indices]
            - left[:, right_indices] * right[:, left_indices]
        )

    def _validate_increment(self, increment: torch.Tensor) -> None:
        """Validate one increment against the configured path dimension."""
        if increment.ndim != 2:
            raise ValueError("increment must have shape [batch, path_dim].")
        if increment.shape[0] <= 0:
            raise ValueError("batch size must be positive.")
        if increment.shape[1] != self.path_dim:
            raise ValueError("increment width does not match path_dim.")
        if not increment.is_floating_point():
            raise ValueError("increment must use a floating-point dtype.")

    def _validate_state(
        self,
        state: LogSignatureState,
        batch_size: int,
        reference: torch.Tensor,
    ) -> None:
        """Validate state dimensions, device, and dtype."""
        expected_first = (batch_size, self.path_dim)
        expected_second = (batch_size, self.second_level_size)
        if state.first_level.shape != expected_first:
            raise ValueError("first-level state has an incompatible shape.")
        if state.second_level.shape != expected_second:
            raise ValueError("second-level state has an incompatible shape.")
        for values in (state.first_level, state.second_level):
            if values.device != reference.device:
                raise ValueError("state and input must share a device.")
            if values.dtype != reference.dtype:
                raise ValueError("state and input must share a dtype.")


class SelectiveTensorSketchCore(LogSignatureCore):
    """Sketch the symmetric endpoint term and retain Lie area exactly.

    This attributed variant applies a degree-two TensorSketch to the
    symmetric rank-one component of the depth-two signature. The log-
    signature state update remains exact. Each fixed sketch induces a PSD
    prefix kernel; its expectation matches the full depth-two signature
    kernel for fixed inputs independent of the sampled sketch.

    Args:
        path_dim: Dimension of each path increment.
        sketch_dim: Number of TensorSketch output coordinates.
        seed: Seed used to create fixed CountSketch hashes and signs.

    Raises:
        ValueError: If sketch_dim is not positive.
    """

    left_hash: torch.Tensor
    left_sign: torch.Tensor
    right_hash: torch.Tensor
    right_sign: torch.Tensor

    def __init__(
        self,
        path_dim: int,
        sketch_dim: int,
        seed: int = 0,
    ) -> None:
        super().__init__(path_dim)
        if sketch_dim <= 0:
            raise ValueError("sketch_dim must be positive.")

        self.sketch_dim = sketch_dim
        self.feature_size += sketch_dim
        generator = torch.Generator(device="cpu").manual_seed(seed)
        self.register_buffer(
            "left_hash",
            torch.randint(sketch_dim, (path_dim,), generator=generator),
        )
        self.register_buffer(
            "left_sign",
            torch.randint(0, 2, (path_dim,), generator=generator)
            .to(torch.get_default_dtype())
            .mul_(2)
            .sub_(1),
        )
        self.register_buffer(
            "right_hash",
            torch.randint(sketch_dim, (path_dim,), generator=generator),
        )
        self.register_buffer(
            "right_sign",
            torch.randint(0, 2, (path_dim,), generator=generator)
            .to(torch.get_default_dtype())
            .mul_(2)
            .sub_(1),
        )

    def features(self, state: LogSignatureState) -> torch.Tensor:
        """Return exact Lie features and a sketched symmetric feature.

        Args:
            state: Step-two log-signature state with matching dimensions.

        Returns:
            Explicit feature tensor with shape
            [batch, 1 + path_dim + q + sketch_dim].
        """
        self._validate_state(
            state,
            state.first_level.shape[0],
            state.first_level,
        )
        first_level = state.first_level
        left = self._count_sketch(
            first_level,
            self.left_hash,
            self.left_sign,
        )
        right = self._count_sketch(
            first_level,
            self.right_hash,
            self.right_sign,
        )

        fft_dtype = (
            torch.float64
            if first_level.dtype == torch.float64
            else torch.float32
        )
        left_frequency = torch.fft.rfft(left.to(fft_dtype), dim=-1)
        right_frequency = torch.fft.rfft(right.to(fft_dtype), dim=-1)
        symmetric_sketch = torch.fft.irfft(
            left_frequency * right_frequency,
            n=self.sketch_dim,
            dim=-1,
        ).to(first_level.dtype)

        constant = first_level.new_ones(first_level.shape[0], 1)
        return torch.cat(
            (
                constant,
                first_level,
                state.second_level * 2.0**0.5,
                0.5 * symmetric_sketch,
            ),
            dim=-1,
        )

    def _count_sketch(
        self,
        values: torch.Tensor,
        hash_indices: torch.Tensor,
        signs: torch.Tensor,
    ) -> torch.Tensor:
        """Apply one fixed CountSketch map across the feature dimension."""
        indices = hash_indices.to(device=values.device).expand(
            values.shape[0],
            -1,
        )
        signed_values = values * signs.to(
            device=values.device,
            dtype=values.dtype,
        )
        return values.new_zeros(
            values.shape[0],
            self.sketch_dim,
        ).scatter_add(1, indices, signed_values)
