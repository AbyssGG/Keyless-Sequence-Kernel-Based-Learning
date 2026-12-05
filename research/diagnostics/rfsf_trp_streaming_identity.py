"""Checks the RFSF-TRP feature recurrence derived from its feature equation.

This standalone diagnostic independently compares the nested-sum definition in
Eq. 38 of Tóth et al. with an online recurrence. It does not implement a KSKBL
candidate, copy the authors' code, benchmark hardware, or reproduce experiments.
"""

from __future__ import annotations

from itertools import combinations
from typing import Any, Callable

import numpy as np


def _projected_increments(
    points: np.ndarray,
    frequencies: list[np.ndarray],
    projections: list[np.ndarray],
) -> list[np.ndarray]:
    """Computes one projected random Fourier increment stream per level."""
    feature_dim = projections[0].shape[1]
    scale = np.sqrt(feature_dim)
    projected_levels = []

    for frequency, projection in zip(frequencies, projections):
        phases = points @ frequency
        embedding = (
            np.concatenate((np.cos(phases), np.sin(phases)), axis=1) / scale
        )
        increments = np.diff(embedding, axis=0)
        projected_levels.append(increments @ projection)

    return projected_levels


def _explicit_features(
    projected_levels: list[np.ndarray],
) -> np.ndarray:
    """Evaluates the nested increasing-index sums in the feature definition."""
    level_count = len(projected_levels)
    feature_dim = projected_levels[0].shape[1]
    scale = np.sqrt(feature_dim)
    features = [np.ones(feature_dim) / scale]

    for degree in range(1, level_count + 1):
        total = np.zeros(feature_dim)
        increment_count = projected_levels[0].shape[0]
        for indices in combinations(range(increment_count), degree):
            term = np.ones(feature_dim)
            for level, increment_index in enumerate(indices):
                term *= projected_levels[level][increment_index]
            total += term
        features.append(total / scale)

    return np.concatenate(features)


def _streaming_features(
    projected_levels: list[np.ndarray],
) -> np.ndarray:
    """Evaluates the same feature with a fixed-size descending update."""
    level_count = len(projected_levels)
    feature_dim = projected_levels[0].shape[1]
    scale = np.sqrt(feature_dim)
    state = [np.ones(feature_dim)]
    state.extend(np.zeros(feature_dim) for _ in range(level_count))
    increment_count = projected_levels[0].shape[0]

    for increment_index in range(increment_count):
        for degree in range(level_count, 0, -1):
            state[degree] += (
                state[degree - 1]
                * projected_levels[degree - 1][increment_index]
            )

    return np.concatenate([level / scale for level in state])


def _sample_parameters(
    input_dim: int,
    feature_dim: int,
    level_count: int,
    rng: np.random.Generator,
) -> tuple[list[np.ndarray], list[np.ndarray]]:
    """Samples independent RFF weights and tensor projection factors."""
    frequencies = [
        rng.normal(size=(input_dim, feature_dim)) for _ in range(level_count)
    ]
    projections = [
        rng.normal(size=(2 * feature_dim, feature_dim))
        for _ in range(level_count)
    ]
    return frequencies, projections


def _diagonal_projected_increments(
    points: np.ndarray,
    frequencies_by_sample: list[list[np.ndarray]],
) -> list[list[np.ndarray]]:
    """Computes independent two-dimensional RFF increments for each level."""
    projected_levels = []
    for sample_frequencies in frequencies_by_sample:
        sample_levels = []
        for frequency in sample_frequencies:
            phases = points @ frequency
            embedding = np.stack((np.cos(phases), np.sin(phases)), axis=1)
            sample_levels.append(np.diff(embedding, axis=0))
        projected_levels.append(sample_levels)
    return projected_levels


def _explicit_diagonal_features(
    projected_levels: list[list[np.ndarray]],
) -> np.ndarray:
    """Evaluates the RFSF-DP tensor sums by explicit index enumeration."""
    sample_count = len(projected_levels)
    level_count = len(projected_levels[0])
    increment_count = projected_levels[0][0].shape[0]
    sample_degree_features = []

    for sample_levels in projected_levels:
        degree_features = [np.ones(1)]
        for degree in range(1, level_count + 1):
            total = np.zeros((2,) * degree)
            for indices in combinations(range(increment_count), degree):
                term = np.ones(1)
                for level, increment_index in enumerate(indices):
                    term = np.multiply.outer(
                        term, sample_levels[level][increment_index]
                    )
                total += term.reshape((2,) * degree)
            degree_features.append(total.reshape(-1))
        sample_degree_features.append(degree_features)

    degree_features = [
        np.concatenate(
            [
                sample_features[degree]
                for sample_features in sample_degree_features
            ]
        )
        for degree in range(level_count + 1)
    ]
    return np.concatenate(degree_features) / np.sqrt(sample_count)


def _streaming_diagonal_features(
    projected_levels: list[list[np.ndarray]],
) -> np.ndarray:
    """Evaluates the RFSF-DP feature with descending tensor updates."""
    sample_count = len(projected_levels)
    level_count = len(projected_levels[0])
    increment_count = projected_levels[0][0].shape[0]
    states = []

    for _ in range(sample_count):
        state = [np.ones(1)]
        state.extend(
            np.zeros(2**degree) for degree in range(1, level_count + 1)
        )
        states.append(state)

    for increment_index in range(increment_count):
        for state, sample_levels in zip(states, projected_levels):
            for degree in range(level_count, 0, -1):
                tensor_increment = np.kron(
                    state[degree - 1],
                    sample_levels[degree - 1][increment_index],
                )
                state[degree] += tensor_increment

    degree_features = [
        np.concatenate([state[degree] for state in states])
        for degree in range(level_count + 1)
    ]
    return np.concatenate(degree_features) / np.sqrt(sample_count)


def _audit_prefix_features(
    points: np.ndarray,
    project: Callable[[np.ndarray], Any],
    explicit_features: Callable[[Any], np.ndarray],
    streaming_features: Callable[[Any], np.ndarray],
) -> tuple[float, float, int]:
    """Compares explicit and streaming features for every sequence prefix.

    Returns:
        A tuple of maximum recurrence error, minimum Gram eigenvalue, and the
        number of input prefixes checked.

    Raises:
        AssertionError: If the recurrence differs from the nested sums or the
            finite feature Gram matrix is not positive semidefinite within
            floating-point tolerance.
    """
    maximum_error = 0.0
    prefix_features = []

    for prefix_length in range(1, len(points) + 1):
        projected_levels = project(points[:prefix_length])
        explicit = explicit_features(projected_levels)
        streaming = streaming_features(projected_levels)
        error = float(np.max(np.abs(explicit - streaming)))
        maximum_error = max(maximum_error, error)
        if not np.allclose(explicit, streaming, rtol=1e-12, atol=1e-12):
            raise AssertionError(
                f"Feature mismatch at prefix length {prefix_length}"
            )
        prefix_features.append(streaming)

    feature_matrix = np.stack(prefix_features)
    gram = feature_matrix @ feature_matrix.T
    minimum_eigenvalue = float(np.linalg.eigvalsh(gram).min())
    if minimum_eigenvalue < -1e-10:
        raise AssertionError(
            "The finite feature Gram matrix is not positive semidefinite"
        )

    return maximum_error, minimum_eigenvalue, len(points)


def audit_streaming_identity() -> tuple[float, float, int]:
    """Checks RFSF-TRP sums, prefix outputs, and realized-kernel PSD."""
    rng = np.random.default_rng(20261205)
    points = rng.normal(size=(8, 3))
    frequencies, projections = _sample_parameters(3, 5, 3, rng)

    def project(prefix: np.ndarray) -> list[np.ndarray]:
        return _projected_increments(prefix, frequencies, projections)

    return _audit_prefix_features(
        points, project, _explicit_features, _streaming_features
    )


def audit_diagonal_streaming_identity() -> tuple[float, float, int]:
    """Checks RFSF-DP sums, prefix outputs, and realized-kernel PSD."""
    rng = np.random.default_rng(20261206)
    points = rng.normal(size=(8, 3))
    frequencies_by_sample = [
        [rng.normal(size=3) for _ in range(3)] for _ in range(3)
    ]

    def project(prefix: np.ndarray) -> list[list[np.ndarray]]:
        return _diagonal_projected_increments(prefix, frequencies_by_sample)

    return _audit_prefix_features(
        points,
        project,
        _explicit_diagonal_features,
        _streaming_diagonal_features,
    )


def main() -> None:
    """Prints the finite RFSF-TRP and RFSF-DP diagnostic checks."""
    maximum_error, minimum_eigenvalue, prefix_count = audit_streaming_identity()
    print("RFSF-TRP:")
    print(f"  Input prefixes checked: {prefix_count}")
    print(f"  Maximum explicit/streaming error: {maximum_error:.3e}")
    print(f"  Minimum feature Gram eigenvalue: {minimum_eigenvalue:.3e}")
    maximum_error, minimum_eigenvalue, prefix_count = (
        audit_diagonal_streaming_identity()
    )
    print("RFSF-DP:")
    print(f"  Input prefixes checked: {prefix_count}")
    print(f"  Maximum explicit/streaming error: {maximum_error:.3e}")
    print(f"  Minimum feature Gram eigenvalue: {minimum_eigenvalue:.3e}")


if __name__ == "__main__":
    main()
