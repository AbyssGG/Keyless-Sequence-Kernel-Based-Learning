"""Correctness tests for the attributed selective TensorSketch variant."""

import itertools

import pytest
import torch

from experiments.synthetic.selective_tensorsketch import (
    _tensorsketch_variance_bound_gram_rmse,
)
from kskbl import SelectiveTensorSketchCore


def test_tensor_sketch_matches_explicit_tensor_count_sketch() -> None:
    """FFT convolution matches hashing each Kronecker coordinate."""
    core = SelectiveTensorSketchCore(path_dim=3, sketch_dim=7, seed=19)
    values = torch.tensor([[0.2, -1.5, 2.0]], dtype=torch.double)
    state = core.init_state(1, dtype=torch.double)
    features, _ = core.step(values, state)

    expected = torch.zeros(7, dtype=torch.double)
    left_hash = core.left_hash.tolist()
    right_hash = core.right_hash.tolist()
    left_sign = core.left_sign.tolist()
    right_sign = core.right_sign.tolist()
    for left_index, right_index in itertools.product(range(3), repeat=2):
        bucket = (
            left_hash[left_index] + right_hash[right_index]
        ) % core.sketch_dim
        sign = left_sign[left_index] * right_sign[right_index]
        expected[bucket] += (
            sign * values[0, left_index] * values[0, right_index] / 2
        )

    torch.testing.assert_close(features[0, -core.sketch_dim :], expected)


def test_each_fixed_sketch_induces_a_psd_kernel() -> None:
    """Explicit features give a PSD Gram matrix for each random map."""
    core = SelectiveTensorSketchCore(path_dim=4, sketch_dim=9, seed=4).double()
    increments = torch.randn(8, 5, 4, dtype=torch.double)
    features, _ = core(increments)
    final_features = features[:, -1]
    gram = final_features @ final_features.T

    assert torch.allclose(gram, gram.T, atol=1e-12, rtol=1e-12)
    assert torch.linalg.eigvalsh(gram).min() >= -1e-10


def test_tensor_sketch_expectation_matches_quadratic_kernel_exhaustively() -> (
    None
):
    """Uniform tiny hash/sign maps give the exact dot-square expectation."""
    sketch_dim = 2
    first = (1.0, -2.0)
    second = (-0.5, 3.0)
    bucket_maps = list(itertools.product(range(sketch_dim), repeat=2))
    sign_maps = list(itertools.product((-1.0, 1.0), repeat=2))
    estimates = []

    for left_hash, right_hash, left_sign, right_sign in itertools.product(
        bucket_maps,
        bucket_maps,
        sign_maps,
        sign_maps,
    ):
        first_sketch = _explicit_tensor_sketch(
            first,
            (left_hash, right_hash),
            (left_sign, right_sign),
            sketch_dim,
        )
        second_sketch = _explicit_tensor_sketch(
            second,
            (left_hash, right_hash),
            (left_sign, right_sign),
            sketch_dim,
        )
        estimates.append(
            sum(
                left * right
                for left, right in zip(
                    first_sketch,
                    second_sketch,
                    strict=True,
                )
            )
        )

    expected = (sum(x * y for x, y in zip(first, second, strict=True))) ** 2
    assert sum(estimates) / len(estimates) == pytest.approx(expected)


def test_count_sketch_variance_identity_matches_exhaustive_maps() -> None:
    """The pairwise collision formula equals exact map variance."""
    values = (1.0, -2.0, 0.5)
    other_values = (-0.5, 1.5, 2.0)
    sketch_dim = 2
    hash_maps = list(itertools.product(range(sketch_dim), repeat=len(values)))
    sign_maps = list(itertools.product((-1.0, 1.0), repeat=len(values)))
    exact_inner_product = sum(
        left * right for left, right in zip(values, other_values, strict=True)
    )
    squared_errors = []

    for hashes, signs in itertools.product(hash_maps, sign_maps):
        first = _explicit_count_sketch(
            values,
            hashes,
            signs,
            sketch_dim,
        )
        second = _explicit_count_sketch(
            other_values,
            hashes,
            signs,
            sketch_dim,
        )
        estimate = sum(
            left * right for left, right in zip(first, second, strict=True)
        )
        squared_errors.append((estimate - exact_inner_product) ** 2)

    expected_variance = (
        sum(
            (
                values[left] * other_values[right]
                + values[right] * other_values[left]
            )
            ** 2
            for left in range(len(values))
            for right in range(left + 1, len(values))
        )
        / sketch_dim
    )

    assert sum(squared_errors) / len(squared_errors) == pytest.approx(
        expected_variance
    )


def test_tensor_sketch_does_not_inherit_exact_flat_sketch_variance() -> None:
    """Structured TensorSketch maps invalidate naive exact variance transfer."""
    first = (1.0, -2.0)
    second = (-0.5, 3.0)
    sketch_dim = 2
    observed_variance = _exhaustive_tensor_sketch_pair_variance(
        first,
        second,
        sketch_dim,
    )
    first_tensor = tuple(
        left * right for left, right in itertools.product(first, repeat=2)
    )
    second_tensor = tuple(
        left * right for left, right in itertools.product(second, repeat=2)
    )
    naive_flat_variance = (
        sum(
            (
                first_tensor[left] * second_tensor[right]
                + first_tensor[right] * second_tensor[left]
            )
            ** 2
            for left in range(len(first_tensor))
            for right in range(left + 1, len(first_tensor))
        )
        / sketch_dim
    )

    assert observed_variance == pytest.approx(804.0)
    assert naive_flat_variance == pytest.approx(648.0)
    assert observed_variance != pytest.approx(naive_flat_variance)


def _exhaustive_tensor_sketch_pair_variance(
    first: tuple[float, ...],
    second: tuple[float, ...],
    sketch_dim: int,
) -> float:
    """Compute exact pair variance over all tiny TensorSketch maps."""
    bucket_maps = list(itertools.product(range(sketch_dim), repeat=2))
    sign_maps = list(itertools.product((-1.0, 1.0), repeat=2))
    squared_errors = []
    exact_kernel = (
        sum(left * right for left, right in zip(first, second, strict=True))
        ** 2
    )
    for choices in itertools.product(
        bucket_maps,
        bucket_maps,
        sign_maps,
        sign_maps,
    ):
        hashes = (choices[0], choices[1])
        signs = (choices[2], choices[3])
        first_sketch = _explicit_tensor_sketch(
            first,
            hashes,
            signs,
            sketch_dim,
        )
        second_sketch = _explicit_tensor_sketch(
            second,
            hashes,
            signs,
            sketch_dim,
        )
        estimate = sum(
            left * right
            for left, right in zip(first_sketch, second_sketch, strict=True)
        )
        squared_errors.append((estimate - exact_kernel) ** 2)
    return sum(squared_errors) / len(squared_errors)


def test_tensorsketch_gram_variance_is_below_theoretical_bound() -> None:
    """Exhaustive tiny maps satisfy the scaled TensorSketch variance bound."""
    sketch_dim = 2
    values = ((1.0, -2.0), (-0.5, 3.0))
    empirical_mean_squared_error = (
        _exhaustive_tensorsketch_gram_mean_squared_error(values, sketch_dim)
    )
    variance_bound_rms = _tensorsketch_variance_bound_gram_rmse(
        torch.tensor(values, dtype=torch.float64),
        sketch_dim,
    )
    assert empirical_mean_squared_error <= variance_bound_rms**2 + 1e-12


def _exhaustive_tensorsketch_gram_mean_squared_error(
    values: tuple[tuple[float, ...], ...],
    sketch_dim: int,
) -> float:
    """Average Gram squared error over every tiny hash/sign assignment."""
    bucket_maps = list(itertools.product(range(sketch_dim), repeat=2))
    sign_maps = list(itertools.product((-1.0, 1.0), repeat=2))
    map_squared_errors = []

    for map_choices in itertools.product(
        bucket_maps,
        bucket_maps,
        sign_maps,
        sign_maps,
    ):
        hashes = (map_choices[0], map_choices[1])
        signs = (map_choices[2], map_choices[3])
        features = [
            tuple(
                value / 2
                for value in _explicit_tensor_sketch(
                    path,
                    hashes,
                    signs,
                    sketch_dim,
                )
            )
            for path in values
        ]
        _append_tensorsketch_gram_errors(map_squared_errors, values, features)
    return sum(map_squared_errors) / len(map_squared_errors)


def _append_tensorsketch_gram_errors(
    squared_errors: list[float],
    values: tuple[tuple[float, ...], ...],
    features: list[tuple[float, ...]],
) -> None:
    """Append all Gram-entry squared errors for one shared random map."""
    for row in range(len(values)):
        for column in range(len(values)):
            estimate = sum(
                left * right
                for left, right in zip(
                    features[row],
                    features[column],
                    strict=True,
                )
            )
            exact_dot = sum(
                left * right
                for left, right in zip(
                    values[row],
                    values[column],
                    strict=True,
                )
            )
            exact = exact_dot**2 / 4
            squared_errors.append((estimate - exact) ** 2)


def test_state_dict_restores_the_fixed_sketch() -> None:
    """Hash and sign buffers preserve the feature map across reloads."""
    expected_core = SelectiveTensorSketchCore(
        path_dim=3,
        sketch_dim=7,
        seed=12,
    )
    actual_core = SelectiveTensorSketchCore(
        path_dim=3,
        sketch_dim=7,
        seed=99,
    )
    actual_core.load_state_dict(expected_core.state_dict())
    increments = torch.randn(2, 4, 3)

    expected, _ = expected_core(increments)
    actual, _ = actual_core(increments)

    torch.testing.assert_close(actual, expected)


def test_sketch_matches_log_signature_state_and_chunking() -> None:
    """The sketch changes the feature, not the exact recurrent state."""
    core = SelectiveTensorSketchCore(path_dim=3, sketch_dim=8, seed=7).double()
    increments = torch.randn(2, 6, 3, dtype=torch.double)
    full_features, full_state = core(increments)
    state = core.init_state(2, dtype=torch.double)
    feature_parts = []
    for start, end in ((0, 2), (2, 6)):
        features, state = core.forward_chunk(
            increments[:, start:end],
            state,
        )
        feature_parts.append(features)

    torch.testing.assert_close(torch.cat(feature_parts, dim=1), full_features)
    torch.testing.assert_close(state.first_level, full_state.first_level)
    torch.testing.assert_close(state.second_level, full_state.second_level)


def test_gradcheck_for_sketch_features() -> None:
    """CountSketch scatter and FFT convolution support autograd."""
    core = SelectiveTensorSketchCore(path_dim=3, sketch_dim=8, seed=3).double()
    increments = torch.randn(
        1,
        3,
        3,
        dtype=torch.double,
        requires_grad=True,
    )

    assert torch.autograd.gradcheck(
        lambda values: core(values)[0],
        (increments,),
    )


def test_invalid_sketch_dimension_is_rejected() -> None:
    """The random feature map requires a positive output width."""
    with pytest.raises(ValueError, match="sketch_dim"):
        SelectiveTensorSketchCore(path_dim=3, sketch_dim=0)


def _explicit_tensor_sketch(
    values: tuple[float, ...],
    hashes: tuple[tuple[int, ...], tuple[int, ...]],
    signs: tuple[tuple[float, ...], tuple[float, ...]],
    sketch_dim: int,
) -> tuple[float, ...]:
    """CountSketch all coordinates of a rank-one order-two tensor."""
    result = [0.0] * sketch_dim
    for left_index, right_index in itertools.product(
        range(len(values)),
        repeat=2,
    ):
        bucket = (hashes[0][left_index] + hashes[1][right_index]) % sketch_dim
        sign = signs[0][left_index] * signs[1][right_index]
        result[bucket] += sign * values[left_index] * values[right_index]
    return tuple(result)


def _explicit_count_sketch(
    values: tuple[float, ...],
    hashes: tuple[int, ...],
    signs: tuple[float, ...],
    sketch_dim: int,
) -> tuple[float, ...]:
    """Apply one CountSketch map to an explicit coordinate vector."""
    result = [0.0] * sketch_dim
    for value, bucket, sign in zip(values, hashes, signs, strict=True):
        result[bucket] += value * sign
    return tuple(result)
