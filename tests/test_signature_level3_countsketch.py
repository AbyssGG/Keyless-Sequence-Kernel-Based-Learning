"""Tests for the isolated third-level signature CountSketch experiment."""

import itertools

import torch

from experiments.synthetic.signature_level3_countsketch import (
    CountSketchMap,
    LOWER_LEVEL_WIDTH,
    LEVEL_THREE_WIDTH,
    apply_count_sketch,
    make_count_sketch,
    project_signature_features,
)
from experiments.synthetic.associative_recall_one_hot import PATH_DIM


def test_count_sketch_matches_sparse_matrix_reference() -> None:
    """The scatter implementation matches the explicit signed hash map."""
    features = torch.arange(30, dtype=torch.float32).reshape(3, 10)
    sketch = make_count_sketch(input_dim=10, output_dim=4, seed=17)

    actual = apply_count_sketch(features, sketch)
    expected = torch.zeros(3, sketch.output_dim)
    for input_index in range(features.shape[1]):
        bucket = int(sketch.hash_indices[input_index])
        sign = sketch.signs[input_index]
        expected[:, bucket] += sign * features[:, input_index]

    assert torch.equal(actual, expected)


def test_count_sketch_seed_reproduces_hashes_and_signs() -> None:
    """A fixed seed creates a repeatable projection."""
    first = make_count_sketch(input_dim=64, output_dim=8, seed=29)
    second = make_count_sketch(input_dim=64, output_dim=8, seed=29)

    assert torch.equal(first.hash_indices, second.hash_indices)
    assert torch.equal(first.signs, second.signs)
    assert set(first.signs.tolist()) == {-1.0, 1.0}
    assert int(first.hash_indices.min()) >= 0
    assert int(first.hash_indices.max()) < first.output_dim


def test_tiny_count_sketch_maps_are_unbiased_for_inner_products() -> None:
    """Exhaustive tiny maps average to the dense inner product."""
    left = torch.tensor([1.0, -2.0, 0.5])
    right = torch.tensor([0.5, 4.0, -3.0])
    estimates = []
    for buckets in itertools.product(range(2), repeat=3):
        for signs in itertools.product((-1.0, 1.0), repeat=3):
            sketch = CountSketchMap(
                hash_indices=torch.tensor(buckets),
                signs=torch.tensor(signs),
                output_dim=2,
            )
            projected_left = apply_count_sketch(left.unsqueeze(0), sketch)
            projected_right = apply_count_sketch(right.unsqueeze(0), sketch)
            estimates.append((projected_left * projected_right).sum())

    mean_estimate = torch.stack(estimates).mean()

    assert torch.allclose(mean_estimate, left @ right)


def test_signature_projection_preserves_exact_lower_levels() -> None:
    """Only the third-level signature coordinates are projected."""
    dense_features = torch.randn(
        5,
        LOWER_LEVEL_WIDTH + LEVEL_THREE_WIDTH,
        generator=torch.Generator().manual_seed(41),
    )
    sketch = make_count_sketch(
        input_dim=PATH_DIM**3,
        output_dim=32,
        seed=43,
    )

    projected = project_signature_features(dense_features, sketch)
    gram = projected @ projected.T

    assert projected.shape == (5, LOWER_LEVEL_WIDTH + 32)
    assert torch.equal(
        projected[:, :LOWER_LEVEL_WIDTH],
        dense_features[:, :LOWER_LEVEL_WIDTH],
    )
    assert torch.allclose(gram, gram.T, atol=1e-6, rtol=1e-6)
    assert torch.linalg.eigvalsh(gram).min() >= -1e-5
