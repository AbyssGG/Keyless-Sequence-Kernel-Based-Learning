"""Tests for recursively maintained third-level signature TensorSketches."""

from __future__ import annotations

import pytest
import torch

from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from kskbl.core import TruncatedSignatureCore


def _project_dense_level_three(
    values: torch.Tensor,
    model: RecursiveSignature3TensorSketch,
) -> torch.Tensor:
    """Apply the model's fixed TensorSketch map to dense third-level values."""
    path_dim = model.path_dim
    sketch_dim = model.sketch_dim
    hash_first, hash_second, hash_third = model.hash_vectors
    sign_first, sign_second, sign_third = model.sign_vectors

    indices = (
        hash_first[:, None, None]
        + hash_second[None, :, None]
        + hash_third[None, None, :]
    ) % sketch_dim
    signs = (
        sign_first[:, None, None]
        * sign_second[None, :, None]
        * sign_third[None, None, :]
    )
    output = values.new_zeros(values.shape[0], sketch_dim)
    return output.scatter_add(
        1,
        indices.reshape(1, path_dim**3).expand(values.shape[0], -1),
        values * signs.reshape(1, path_dim**3).to(dtype=values.dtype),
    )


def _project_dense_features(
    features: torch.Tensor,
    model: RecursiveSignature3TensorSketch,
) -> torch.Tensor:
    """Keep dense levels zero to two and project the third level."""
    lower_width = 1 + model.path_dim + model.path_dim**2
    level_three = features[..., lower_width:]
    projected = _project_dense_level_three(
        level_three.reshape(-1, model.path_dim**3),
        model,
    ).reshape(*features.shape[:-1], model.sketch_dim)
    return torch.cat((features[..., :lower_width], projected), dim=-1)


@pytest.mark.parametrize(
    ("path_dim", "sketch_dim"),
    ((1, 1), (2, 3), (3, 7), (10, 32)),
)
def test_recursive_prefixes_equal_dense_projected_prefixes(
    path_dim: int,
    sketch_dim: int,
) -> None:
    """The recurrence should match one fixed projection at every prefix."""
    torch.manual_seed(15)
    increments = torch.randn(2, 6, path_dim, dtype=torch.float64)
    compressed = RecursiveSignature3TensorSketch(
        path_dim,
        sketch_dim,
        seed=42,
    ).double()
    dense = TruncatedSignatureCore(path_dim, depth=3)
    dense_features, _ = dense(increments)

    compressed_features, _ = compressed(increments)

    torch.testing.assert_close(
        compressed_features,
        _project_dense_features(dense_features, compressed),
        rtol=1e-10,
        atol=1e-10,
    )


def test_recursive_state_continues_across_chunks() -> None:
    """Passing the state between chunks should preserve the same prefixes."""
    torch.manual_seed(16)
    increments = torch.randn(2, 7, 3)
    model = RecursiveSignature3TensorSketch(3, 11, seed=7)
    whole_features, whole_state = model(increments)
    first_features, state = model(increments[:, :3])
    second_features, state = model(increments[:, 3:], state)

    torch.testing.assert_close(
        torch.cat((first_features, second_features), dim=1),
        whole_features,
    )
    for whole_value, chunked_value in zip(
        (
            whole_state.level_zero,
            whole_state.level_one,
            whole_state.level_two,
            whole_state.level_three_sketch,
        ),
        (
            state.level_zero,
            state.level_one,
            state.level_two,
            state.level_three_sketch,
        ),
    ):
        torch.testing.assert_close(whole_value, chunked_value)


def test_forward_chunk_matches_forward_with_explicit_state() -> None:
    """The shared chunk interface delegates to the same E4 state update."""
    torch.manual_seed(161)
    increments = torch.randn(2, 6, 3)
    model = RecursiveSignature3TensorSketch(3, 11, seed=7)
    _, continuation = model(increments[:, :2])
    mask = torch.tensor([[True, False, True, True], [True, True, False, True]])

    expected_features, expected_state = model(
        increments[:, 2:], continuation, mask
    )
    actual_features, actual_state = model.forward_chunk(
        increments[:, 2:], continuation, mask
    )

    torch.testing.assert_close(actual_features, expected_features)
    for actual, expected in zip(
        (
            actual_state.level_zero,
            actual_state.level_one,
            actual_state.level_two,
            actual_state.level_three_sketch,
        ),
        (
            expected_state.level_zero,
            expected_state.level_one,
            expected_state.level_two,
            expected_state.level_three_sketch,
        ),
        strict=True,
    ):
        torch.testing.assert_close(actual, expected)


def test_recursive_and_dense_projection_input_gradients_match() -> None:
    """The projected state recurrence should preserve input gradients."""
    torch.manual_seed(17)
    increments = torch.randn(2, 4, 2, dtype=torch.float64, requires_grad=True)
    model = RecursiveSignature3TensorSketch(2, 5, seed=18).double()
    dense = TruncatedSignatureCore(2, depth=3)
    weights = torch.randn(2, 4, model.feature_size, dtype=torch.float64)

    recursive_features, _ = model(increments)
    recursive_loss = (recursive_features * weights).sum()
    recursive_gradient = torch.autograd.grad(recursive_loss, increments)[0]

    dense_features, _ = dense(increments)
    projected_features = _project_dense_features(dense_features, model)
    dense_loss = (projected_features * weights).sum()
    dense_gradient = torch.autograd.grad(dense_loss, increments)[0]

    torch.testing.assert_close(
        recursive_gradient,
        dense_gradient,
        rtol=1e-10,
        atol=1e-10,
    )


def test_fixed_projected_features_define_a_psd_gram_matrix() -> None:
    """Any fixed explicit projected feature map yields a PSD Gram matrix."""
    torch.manual_seed(19)
    increments = torch.randn(12, 5, 2)
    model = RecursiveSignature3TensorSketch(2, 9, seed=20)
    prefix_features, _ = model(increments)
    final_features = prefix_features[:, -1]
    # Run the PSD diagnostic in float64: the FP32 eigensolver reports a
    # negative eigenvalue around -2e-5 for this low-rank Gram matrix on
    # PyTorch 2.2, despite the explicit F @ F.T construction.
    stable_features = final_features.double()
    gram = stable_features @ stable_features.T
    minimum_eigenvalue = torch.linalg.eigvalsh(gram).min().item()

    assert minimum_eigenvalue >= -1e-10


def test_masked_and_empty_chunks_preserve_state() -> None:
    """False mask entries and empty chunks leave a path's state unchanged."""
    model = RecursiveSignature3TensorSketch(2, 7, seed=21)
    increments = torch.randn(2, 3, 2)
    mask = torch.tensor([[True, False, True], [False, False, False]])
    masked_features, masked_state = model(increments, mask=mask)
    reference_features, reference_state = model(
        torch.where(
            mask.unsqueeze(-1), increments, torch.zeros_like(increments)
        )
    )
    empty_features, empty_state = model(increments[:, :0], masked_state)

    torch.testing.assert_close(masked_features, reference_features)
    assert empty_features.shape == (2, 0, model.feature_size)
    for masked_value, reference_value, empty_value in zip(
        (
            masked_state.level_zero,
            masked_state.level_one,
            masked_state.level_two,
            masked_state.level_three_sketch,
        ),
        (
            reference_state.level_zero,
            reference_state.level_one,
            reference_state.level_two,
            reference_state.level_three_sketch,
        ),
        (
            empty_state.level_zero,
            empty_state.level_one,
            empty_state.level_two,
            empty_state.level_three_sketch,
        ),
    ):
        torch.testing.assert_close(masked_value, reference_value)
        torch.testing.assert_close(masked_value, empty_value)


def test_state_uses_sketch_width_instead_of_dense_third_level() -> None:
    """The persistent third-level tensor should have the requested width."""
    path_dim = 12
    sketch_dim = 128
    model = RecursiveSignature3TensorSketch(path_dim, sketch_dim, seed=22)
    state = model.init_state(4)

    assert state.level_three_sketch.shape == (4, sketch_dim)
    assert model.feature_size == 1 + path_dim + path_dim**2 + sketch_dim
    assert state.level_three_sketch.shape[-1] < path_dim**3


def test_input_and_state_must_share_a_device() -> None:
    """A module moved to another device must receive inputs on that device."""
    if not torch.cuda.is_available():
        pytest.skip("CUDA is not available.")
    model = RecursiveSignature3TensorSketch(2, 5, seed=23).cuda()

    with pytest.raises(ValueError, match="share a device"):
        model.step(
            torch.ones(1, 2),
            model.init_state(1),
        )
