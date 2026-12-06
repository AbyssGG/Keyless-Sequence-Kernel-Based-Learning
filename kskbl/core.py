"""Causal truncated-signature features implemented with native PyTorch."""

from __future__ import annotations

import torch
from torch import nn

from kskbl.state import KSKBLState


class TruncatedSignatureCore(nn.Module):
    """Update a finite path-signature feature state without token addresses.

    The recurrence is the standard truncated Chen product for piecewise-linear
    path increments. It is implemented here as an attributed research
    baseline, not as a newly discovered signature algorithm. See Király and
    Oberhauser (2019), Tóth et al. (2025), and the repository's prior-art
    records.

    Args:
        path_dim: Dimension of each path increment.
        depth: Maximum signature level. The state width is
            sum(path_dim**level for level in range(depth + 1)).
    """

    def __init__(self, path_dim: int, depth: int) -> None:
        super().__init__()
        if path_dim <= 0:
            raise ValueError("path_dim must be positive.")
        if depth <= 0:
            raise ValueError("depth must be positive.")

        self.path_dim = path_dim
        self.depth = depth
        self.feature_size = sum(path_dim**level for level in range(depth + 1))

    def init_state(
        self,
        batch_size: int,
        *,
        device: torch.device | str | None = None,
        dtype: torch.dtype | None = None,
    ) -> KSKBLState:
        """Create the identity signature for each batch element.

        Args:
            batch_size: Number of independent paths.
            device: Device for the state. Defaults to CPU.
            dtype: Floating-point dtype. Defaults to PyTorch's default dtype.

        Returns:
            A state whose level zero is one and whose other levels are zero.

        Raises:
            ValueError: If batch_size is not positive or dtype is not floating
                point.
        """
        if batch_size <= 0:
            raise ValueError("batch_size must be positive.")

        state_dtype = torch.get_default_dtype() if dtype is None else dtype
        if not torch.empty((), dtype=state_dtype).is_floating_point():
            raise ValueError("dtype must be floating-point.")

        levels = [torch.ones(batch_size, 1, device=device, dtype=state_dtype)]
        levels.extend(
            torch.zeros(
                batch_size,
                self.path_dim**level,
                device=device,
                dtype=state_dtype,
            )
            for level in range(1, self.depth + 1)
        )
        return KSKBLState(tuple(levels))

    def step(
        self,
        increment: torch.Tensor,
        state: KSKBLState,
    ) -> tuple[torch.Tensor, KSKBLState]:
        """Append one straight-line path segment.

        Args:
            increment: Floating-point tensor with shape [batch, path_dim].
            state: Signature state for the same batch, device, and dtype.

        Returns:
            The flattened feature of the updated prefix and its new state.

        Raises:
            ValueError: If input or state shapes, devices, or dtypes do not
                match this core.
        """
        self._validate_increment(increment)
        self._validate_state(state, increment.shape[0], increment)

        segment_levels = self._segment_signature(increment)
        next_levels = []
        for total_level in range(self.depth + 1):
            components = [
                self._tensor_product(
                    state.levels[total_level - segment_level],
                    segment_levels[segment_level],
                )
                for segment_level in range(total_level + 1)
            ]
            next_levels.append(torch.stack(components).sum(dim=0))

        next_state = KSKBLState(tuple(next_levels))
        return self.features(next_state), next_state

    def forward(
        self,
        increments: torch.Tensor,
        state: KSKBLState | None = None,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, KSKBLState]:
        """Process a causal batch of path increments.

        Args:
            increments: Floating-point tensor with shape
                [batch, length, path_dim]. Each row is an increment, not an
                absolute observation.
            state: Optional state for the prefix preceding this chunk.
            mask: Optional Boolean tensor [batch, length]. False entries
                leave the corresponding path state unchanged.

        Returns:
            Prefix features [batch, length, feature_size] and the final state.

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
            empty = increments.new_empty(
                batch_size,
                0,
                self.feature_size,
            )
            return empty, state
        return torch.stack(prefix_features, dim=1), state

    def forward_chunk(
        self,
        increments: torch.Tensor,
        state: KSKBLState,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, KSKBLState]:
        """Process a chunk and return the state for the next chunk.

        Args:
            increments: Chunk increments with shape
                [batch, length, path_dim].
            state: State carried from the preceding chunk.
            mask: Optional Boolean validity mask for the chunk.

        Returns:
            Prefix features for the chunk and the updated state.
        """
        return self.forward(increments, state, mask)

    def combine(
        self,
        left: KSKBLState,
        right: KSKBLState,
    ) -> KSKBLState:
        """Combine signatures of two consecutive chunks.

        Args:
            left: Signature state for the earlier chunk.
            right: Signature state for the later chunk.

        Returns:
            The signature state of the concatenated path.

        Raises:
            ValueError: If the states have incompatible shapes, devices,
                dtypes, or depths.
        """
        self._validate_state(left, left.levels[0].shape[0], left.levels[0])
        self._validate_state(right, right.levels[0].shape[0], right.levels[0])
        if left.levels[0].shape[0] != right.levels[0].shape[0]:
            raise ValueError("states must have the same batch size.")
        if left.levels[0].device != right.levels[0].device:
            raise ValueError("states must use the same device.")
        if left.levels[0].dtype != right.levels[0].dtype:
            raise ValueError("states must use the same dtype.")

        levels = []
        for total_level in range(self.depth + 1):
            components = [
                self._tensor_product(
                    left.levels[total_level - right_level],
                    right.levels[right_level],
                )
                for right_level in range(total_level + 1)
            ]
            levels.append(torch.stack(components).sum(dim=0))
        return KSKBLState(tuple(levels))

    def features(self, state: KSKBLState) -> torch.Tensor:
        """Flatten all signature levels into one explicit kernel feature.

        Args:
            state: Signature state to flatten.

        Returns:
            Tensor with shape [batch, feature_size].
        """
        self._validate_state(
            state,
            state.levels[0].shape[0],
            state.levels[0],
        )
        return torch.cat(state.levels, dim=-1)

    def _segment_signature(
        self,
        increment: torch.Tensor,
    ) -> tuple[torch.Tensor, ...]:
        """Compute the truncated tensor exponential for one segment."""
        batch_size = increment.shape[0]
        segment_levels = [
            torch.ones(
                batch_size,
                1,
                device=increment.device,
                dtype=increment.dtype,
            )
        ]
        for level in range(1, self.depth + 1):
            power = self._tensor_product(
                segment_levels[-1],
                increment,
            )
            segment_levels.append(power / level)
        return tuple(segment_levels)

    @staticmethod
    def _tensor_product(
        left: torch.Tensor,
        right: torch.Tensor,
    ) -> torch.Tensor:
        """Compute a batchwise tensor product with lexicographic flattening."""
        return torch.einsum("bi,bj->bij", left, right).reshape(
            left.shape[0],
            -1,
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
        state: KSKBLState,
        batch_size: int,
        reference: torch.Tensor,
    ) -> None:
        """Validate state dimensions, device, and dtype."""
        if len(state.levels) != self.depth + 1:
            raise ValueError("state depth does not match this core.")
        for level, values in enumerate(state.levels):
            expected = (batch_size, self.path_dim**level)
            if values.shape != expected:
                raise ValueError("state level has an incompatible shape.")
            if values.device != reference.device:
                raise ValueError("state and input must share a device.")
            if values.dtype != reference.dtype:
                raise ValueError("state and input must share a dtype.")
