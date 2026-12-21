"""Maintain a third-level signature TensorSketch as a recurrent state.

This module is an attributed experimental adaptation of the recursive
TensorSketch signature-feature construction in Tóth et al. (2025). It keeps
signature levels zero through two exact and sketches level three only.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import cast

import torch
from torch import nn


@dataclass(frozen=True)
class CompressedSignature3State:
    """State for a depth-three signature with a sketched third level.

    Attributes:
        level_zero: Tensor with shape [batch, 1], initialized to one.
        level_one: Exact first-level tensor with shape [batch, path_dim].
        level_two: Exact second-level tensor with shape
            [batch, path_dim, path_dim].
        level_three_sketch: TensorSketch of the third-level tensor with
            shape [batch, sketch_dim].
    """

    level_zero: torch.Tensor
    level_one: torch.Tensor
    level_two: torch.Tensor
    level_three_sketch: torch.Tensor


class RecursiveSignature3TensorSketch(nn.Module):
    """Update exact low signature levels and a sketched third level.

    The recurrence maintains the projection of the dense third-level
    signature for every processed prefix. The TensorSketch map is fixed after
    construction. The core is experimental and does not establish a speed
    advantage.

    Args:
        path_dim: Number of coordinates in each path increment.
        sketch_dim: Number of coordinates in the third-level sketch.
        seed: Seed used to create the fixed hashes and signs.
    """

    def __init__(self, path_dim: int, sketch_dim: int, seed: int) -> None:
        super().__init__()
        if path_dim <= 0:
            raise ValueError("path_dim must be positive.")
        if sketch_dim <= 0:
            raise ValueError("sketch_dim must be positive.")

        self.path_dim = path_dim
        self.sketch_dim = sketch_dim
        generator = torch.Generator(device="cpu")
        generator.manual_seed(seed)
        for mode in range(1, 4):
            hash_indices = torch.randint(
                sketch_dim,
                (path_dim,),
                generator=generator,
                dtype=torch.int64,
            )
            signs = torch.randint(
                0,
                2,
                (path_dim,),
                generator=generator,
                dtype=torch.int64,
            ).to(torch.get_default_dtype())
            signs.mul_(2).sub_(1)
            self.register_buffer(f"hash_{mode}", hash_indices)
            self.register_buffer(f"sign_{mode}", signs)

    @property
    def feature_size(self) -> int:
        """Return the output feature width."""
        return 1 + self.path_dim + self.path_dim**2 + self.sketch_dim

    @property
    def hash_vectors(
        self,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Return the fixed hash vectors for the three tensor modes."""
        return (
            cast(torch.Tensor, self._buffers["hash_1"]),
            cast(torch.Tensor, self._buffers["hash_2"]),
            cast(torch.Tensor, self._buffers["hash_3"]),
        )

    @property
    def sign_vectors(
        self,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Return the fixed sign vectors for the three tensor modes."""
        return (
            cast(torch.Tensor, self._buffers["sign_1"]),
            cast(torch.Tensor, self._buffers["sign_2"]),
            cast(torch.Tensor, self._buffers["sign_3"]),
        )

    def init_state(
        self,
        batch_size: int,
        *,
        device: torch.device | str | None = None,
        dtype: torch.dtype | None = None,
    ) -> CompressedSignature3State:
        """Create the identity state for a batch of empty paths.

        Args:
            batch_size: Number of independent paths.
            device: State device. Defaults to CPU.
            dtype: Floating-point state dtype. Defaults to PyTorch's default.

        Returns:
            The empty-path state.

        Raises:
            ValueError: If batch_size is not positive or dtype is not floating
                point.
        """
        if batch_size <= 0:
            raise ValueError("batch_size must be positive.")

        state_dtype = torch.get_default_dtype() if dtype is None else dtype
        if not torch.empty((), dtype=state_dtype).is_floating_point():
            raise ValueError("dtype must be floating-point.")

        return CompressedSignature3State(
            level_zero=torch.ones(
                batch_size, 1, device=device, dtype=state_dtype
            ),
            level_one=torch.zeros(
                batch_size,
                self.path_dim,
                device=device,
                dtype=state_dtype,
            ),
            level_two=torch.zeros(
                batch_size,
                self.path_dim,
                self.path_dim,
                device=device,
                dtype=state_dtype,
            ),
            level_three_sketch=torch.zeros(
                batch_size,
                self.sketch_dim,
                device=device,
                dtype=state_dtype,
            ),
        )

    def step(
        self,
        increment: torch.Tensor,
        state: CompressedSignature3State,
    ) -> tuple[torch.Tensor, CompressedSignature3State]:
        """Append one increment and return the new explicit feature.

        Args:
            increment: Floating-point tensor with shape [batch, path_dim].
            state: State for the preceding prefix with matching batch, device,
                and dtype.

        Returns:
            A tuple containing features [batch, feature_size] and the updated
            state.

        Raises:
            ValueError: If the increment or state has an incompatible shape,
                device, or dtype.
        """
        self._validate_increment(increment)
        self._validate_state(state, increment)

        count_sketches = [
            self._count_sketch(
                increment,
                self.hash_vectors[mode - 1],
                self.sign_vectors[mode - 1],
            )
            for mode in range(1, 4)
        ]
        old_first_sketch = self._count_sketch(
            state.level_one,
            self.hash_vectors[0],
            self.sign_vectors[0],
        )
        old_second_sketch = self._count_sketch_matrix(
            state.level_two,
        )

        dtype = increment.dtype
        spectra = [
            torch.fft.rfft(self._fft_input(values), n=self.sketch_dim, dim=-1)
            for values in (
                count_sketches[0],
                count_sketches[1],
                count_sketches[2],
                old_first_sketch,
                old_second_sketch,
            )
        ]
        next_third_spectrum = (
            spectra[4] * spectra[2]
            + 0.5 * spectra[3] * spectra[1] * spectra[2]
            + (1.0 / 6.0) * spectra[0] * spectra[1] * spectra[2]
        )
        next_third_sketch = torch.fft.irfft(
            next_third_spectrum,
            n=self.sketch_dim,
            dim=-1,
        ).to(dtype=dtype)

        next_first = state.level_one + increment
        next_second = (
            state.level_two
            + torch.einsum("bi,bj->bij", state.level_one, increment)
            + 0.5 * torch.einsum("bi,bj->bij", increment, increment)
        )
        next_state = CompressedSignature3State(
            level_zero=state.level_zero,
            level_one=next_first,
            level_two=next_second,
            level_three_sketch=(state.level_three_sketch + next_third_sketch),
        )
        return self.features(next_state), next_state

    def forward(
        self,
        increments: torch.Tensor,
        state: CompressedSignature3State | None = None,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, CompressedSignature3State]:
        """Process a causal batch of path increments.

        Args:
            increments: Tensor with shape [batch, length, path_dim].
            state: Optional state for the prefix before this chunk.
            mask: Optional Boolean tensor [batch, length]. False entries do
                not change the corresponding path.

        Returns:
            Prefix features [batch, length, feature_size] and the final state.

        Raises:
            ValueError: If input dimensions, dtype, mask, or state are invalid.
        """
        if increments.ndim != 3:
            raise ValueError("increments must have rank three.")
        if increments.shape[0] <= 0:
            raise ValueError("batch size must be positive.")
        if increments.shape[2] != self.path_dim:
            raise ValueError("increment width does not match path_dim.")
        if not increments.is_floating_point():
            raise ValueError("increments must be floating-point.")

        batch_size, length, _ = increments.shape
        if state is None:
            state = self.init_state(
                batch_size,
                device=increments.device,
                dtype=increments.dtype,
            )
        self._validate_state(state, increments)
        if mask is not None:
            if mask.shape != (batch_size, length):
                raise ValueError("mask must have shape [batch, length].")
            if mask.dtype != torch.bool or mask.device != increments.device:
                raise ValueError(
                    "mask must be Boolean and share the input device."
                )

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
            return (
                increments.new_empty(batch_size, 0, self.feature_size),
                state,
            )
        return torch.stack(prefix_features, dim=1), state

    def forward_chunk(
        self,
        increments: torch.Tensor,
        state: CompressedSignature3State,
        mask: torch.Tensor | None = None,
    ) -> tuple[torch.Tensor, CompressedSignature3State]:
        """Process a chunk from an explicit continuation state.

        This convenience method preserves the same mask, dtype, and state
        semantics as :meth:`forward`; it does not introduce a separate
        chunk-composition rule.
        """
        return self.forward(increments, state, mask)

    def features(self, state: CompressedSignature3State) -> torch.Tensor:
        """Concatenate exact levels and the projected third-level state."""
        return torch.cat(
            (
                state.level_zero,
                state.level_one,
                state.level_two.flatten(start_dim=1),
                state.level_three_sketch,
            ),
            dim=-1,
        )

    def _count_sketch(
        self,
        values: torch.Tensor,
        hash_indices: torch.Tensor,
        signs: torch.Tensor,
    ) -> torch.Tensor:
        """Apply one fixed CountSketch to vectors in a batch."""
        batch_size = values.shape[0]
        output = values.new_zeros(batch_size, self.sketch_dim)
        indices = hash_indices.unsqueeze(0).expand(batch_size, -1)
        weighted_values = values * signs.to(dtype=values.dtype)
        return output.scatter_add(1, indices, weighted_values)

    def _count_sketch_matrix(self, values: torch.Tensor) -> torch.Tensor:
        """Sketch a matrix using the combined first and second mode hashes."""
        hash_first = self.hash_vectors[0].unsqueeze(1)
        hash_second = self.hash_vectors[1].unsqueeze(0)
        indices = ((hash_first + hash_second) % self.sketch_dim).reshape(1, -1)
        indices = indices.expand(values.shape[0], -1)
        signs = (
            self.sign_vectors[0].unsqueeze(1)
            * self.sign_vectors[1].unsqueeze(0)
        ).reshape(1, -1)
        output = values.new_zeros(values.shape[0], self.sketch_dim)
        return output.scatter_add(
            1,
            indices,
            values.flatten(start_dim=1) * signs.to(dtype=values.dtype),
        )

    def _fft_input(self, values: torch.Tensor) -> torch.Tensor:
        """Promote low-precision values for FFT backends that require it."""
        if values.dtype in (torch.float16, torch.bfloat16):
            return values.float()
        return values

    def _validate_increment(self, increment: torch.Tensor) -> None:
        """Validate one increment against the configured path dimension."""
        if increment.ndim != 2:
            raise ValueError("increment must have shape [batch, path_dim].")
        if increment.shape[0] <= 0:
            raise ValueError("batch size must be positive.")
        if increment.shape[1] != self.path_dim:
            raise ValueError("increment width does not match path_dim.")
        if not increment.is_floating_point():
            raise ValueError("increment must be floating-point.")
        if self.hash_vectors[0].device != increment.device:
            raise ValueError("module and input must share a device.")

    def _validate_state(
        self,
        state: CompressedSignature3State,
        reference: torch.Tensor,
    ) -> None:
        """Validate state dimensions, device, and dtype."""
        batch_size = reference.shape[0]
        expected_shapes = (
            (batch_size, 1),
            (batch_size, self.path_dim),
            (batch_size, self.path_dim, self.path_dim),
            (batch_size, self.sketch_dim),
        )
        for values, expected in zip(
            (
                state.level_zero,
                state.level_one,
                state.level_two,
                state.level_three_sketch,
            ),
            expected_shapes,
        ):
            if values.shape != expected:
                raise ValueError("state tensor has an incompatible shape.")
            if values.device != reference.device:
                raise ValueError("state and input must share a device.")
            if values.dtype != reference.dtype:
                raise ValueError("state and input must share a dtype.")
