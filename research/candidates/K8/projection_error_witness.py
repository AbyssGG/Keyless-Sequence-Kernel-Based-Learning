"""Numerically checks projection identities for the rejected K8 candidate."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from numpy.typing import NDArray

_RANDOM_SEED = 20261205
_NUM_OBSERVATIONS = 24
_FEATURE_DIMENSION = 7
_STATE_RANK = 3


@dataclass
class RolloutMetrics:
    """Stores measured numerical residuals for the recursive diagnostic."""

    residuals: list[float] = field(default_factory=list)
    initial_error_squared: float = 0.0
    max_recursive_identity_error: float = 0.0
    max_coordinate_identity_error: float = 0.0
    max_cumulative_bound_violation: float = 0.0


def _make_basis(
    generator: np.random.Generator,
    dimension: int,
    rank: int,
) -> NDArray[np.float64]:
    """Returns an orthonormal frame with the requested shape."""
    matrix = generator.standard_normal((dimension, rank))
    orthonormal, _ = np.linalg.qr(matrix, mode="reduced")
    return np.asarray(orthonormal, dtype=np.float64)


def _make_inputs() -> tuple[NDArray[np.float64], list[NDArray[np.float64]]]:
    """Creates normalized features and predetermined causal bases."""
    generator = np.random.default_rng(_RANDOM_SEED)
    features = generator.standard_normal(
        (_NUM_OBSERVATIONS, _FEATURE_DIMENSION)
    )
    features /= np.linalg.norm(features, axis=1, keepdims=True)
    bases = [
        _make_basis(generator, _FEATURE_DIMENSION, _STATE_RANK)
        for _ in range(_NUM_OBSERVATIONS)
    ]
    return features, bases


def _verify_recursive_identity(
    alpha: float,
    next_basis: NDArray[np.float64],
    next_mean: NDArray[np.float64],
    previous_error: NDArray[np.float64],
    error: NDArray[np.float64],
) -> float:
    """Checks the exact ambient error update and orthogonal decomposition."""
    projector = next_basis @ next_basis.T
    complement = np.eye(_FEATURE_DIMENSION) - projector
    expected_error = alpha * projector @ previous_error - complement @ next_mean
    np.testing.assert_allclose(error, expected_error, rtol=1e-12, atol=1e-12)

    residual_norm = np.linalg.norm(complement @ next_mean)
    exact_squared_norm = (
        alpha**2 * np.linalg.norm(projector @ previous_error) ** 2
        + residual_norm**2
    )
    np.testing.assert_allclose(
        np.linalg.norm(error) ** 2,
        exact_squared_norm,
        rtol=1e-11,
        atol=1e-12,
    )
    return float(np.linalg.norm(error - expected_error))


def _verify_coordinate_identity(
    alpha: float,
    next_basis: NDArray[np.float64],
    next_mean: NDArray[np.float64],
    previous_error: NDArray[np.float64],
    state: NDArray[np.float64],
) -> float:
    """Checks the recursive coordinate error against the oracle projection."""
    coordinate_error = state - next_basis.T @ next_mean
    expected_error = alpha * next_basis.T @ previous_error
    np.testing.assert_allclose(
        coordinate_error, expected_error, rtol=1e-12, atol=1e-12
    )
    return float(np.linalg.norm(coordinate_error - expected_error))


def _verify_oracle_reset_identity(
    alpha: float,
    previous_basis: NDArray[np.float64],
    next_basis: NDArray[np.float64],
    previous_mean: NDArray[np.float64],
    new_feature: NDArray[np.float64],
) -> None:
    """Checks the distinct one-step error when the state is oracle-reset."""
    oracle_state = previous_basis.T @ previous_mean
    next_mean = alpha * previous_mean + (1 - alpha) * new_feature
    oracle_next_state = next_basis.T @ next_mean
    reset_next_state = next_basis.T @ (
        alpha * (previous_basis @ oracle_state) + (1 - alpha) * new_feature
    )
    expected_error = (
        -alpha
        * next_basis.T
        @ (np.eye(_FEATURE_DIMENSION) - previous_basis @ previous_basis.T)
        @ previous_mean
    )
    np.testing.assert_allclose(
        reset_next_state - oracle_next_state,
        expected_error,
        rtol=1e-12,
        atol=1e-12,
    )


def _advance_state(
    index: int,
    features: NDArray[np.float64],
    bases: list[NDArray[np.float64]],
    state: NDArray[np.float64],
    error: NDArray[np.float64],
) -> tuple[NDArray[np.float64], NDArray[np.float64], float, float, float]:
    """Advances one recursive state and checks its mathematical identities."""
    alpha = index / (index + 1)
    previous_basis = bases[index - 1]
    next_basis = bases[index]
    previous_mean = features[:index].mean(axis=0)
    next_mean = features[: index + 1].mean(axis=0)
    previous_error = error.copy()
    state = next_basis.T @ (
        alpha * (previous_basis @ state) + (1 - alpha) * features[index]
    )
    error = next_basis @ state - next_mean
    residual = float(
        np.linalg.norm(
            (np.eye(_FEATURE_DIMENSION) - next_basis @ next_basis.T) @ next_mean
        )
    )
    recursive_error = _verify_recursive_identity(
        alpha, next_basis, next_mean, previous_error, error
    )
    coordinate_error = _verify_coordinate_identity(
        alpha, next_basis, next_mean, previous_error, state
    )
    _verify_oracle_reset_identity(
        alpha, previous_basis, next_basis, previous_mean, features[index]
    )
    return state, error, residual, recursive_error, coordinate_error


def _check_cumulative_bound(
    metrics: RolloutMetrics,
    observation_count: int,
    error: NDArray[np.float64],
) -> float:
    """Checks the residual-weighted cumulative reconstruction bound."""
    bound = metrics.initial_error_squared / observation_count**2 + sum(
        (sample_index / observation_count) ** 2 * residual**2
        for sample_index, residual in enumerate(metrics.residuals[1:], start=2)
    )
    violation = float(np.linalg.norm(error) ** 2 - bound)
    if violation > 1e-10:
        raise AssertionError("The cumulative projection bound was violated.")
    return violation


def _run_rollout() -> RolloutMetrics:
    """Runs the recursive finite-dimensional projection experiment."""
    features, bases = _make_inputs()
    metrics = RolloutMetrics()
    initial_mean = features[0]
    initial_basis = bases[0]
    state = initial_basis.T @ initial_mean
    error = initial_basis @ state - initial_mean
    initial_residual = float(
        np.linalg.norm(
            (np.eye(_FEATURE_DIMENSION) - initial_basis @ initial_basis.T)
            @ initial_mean
        )
    )
    metrics.residuals.append(initial_residual)
    metrics.initial_error_squared = float(np.linalg.norm(error) ** 2)

    for index in range(1, _NUM_OBSERVATIONS):
        state, error, residual, recursive_error, coordinate_error = (
            _advance_state(index, features, bases, state, error)
        )
        metrics.residuals.append(residual)
        metrics.max_recursive_identity_error = max(
            metrics.max_recursive_identity_error, recursive_error
        )
        metrics.max_coordinate_identity_error = max(
            metrics.max_coordinate_identity_error, coordinate_error
        )
        violation = _check_cumulative_bound(metrics, index + 1, error)
        metrics.max_cumulative_bound_violation = max(
            metrics.max_cumulative_bound_violation, violation
        )
    return metrics


def _check_moment_order_collision() -> None:
    """Checks that empirical moments collide on a two-token reversal."""
    first_token = np.zeros(_FEATURE_DIMENSION, dtype=np.float64)
    second_token = np.zeros(_FEATURE_DIMENSION, dtype=np.float64)
    first_token[0] = 1.0
    second_token[1] = 1.0
    histories = ([first_token, second_token], [second_token, first_token])
    history_means = [np.mean(history, axis=0) for history in histories]
    history_covariances = [
        np.cov(history, rowvar=False, bias=True) for history in histories
    ]
    np.testing.assert_allclose(history_means[0], history_means[1])
    np.testing.assert_allclose(history_covariances[0], history_covariances[1])
    _, eigenvectors = np.linalg.eigh(history_covariances[0])
    moment_basis = eigenvectors[:, -1:]
    mean_states = [moment_basis.T @ mean for mean in history_means]
    np.testing.assert_allclose(mean_states[0], mean_states[1])


def run_checks() -> dict[str, Any]:
    """Checks recursive and oracle-reset K8 identities in finite dimensions.

    Returns:
        A JSON-serializable record of the experiment and maximum residuals.
    """
    metrics = _run_rollout()
    _check_moment_order_collision()
    return {
        "candidate": "K8",
        "classification": "rejected diagnostic only",
        "seed": _RANDOM_SEED,
        "observations": _NUM_OBSERVATIONS,
        "feature_dimension": _FEATURE_DIMENSION,
        "state_rank": _STATE_RANK,
        "kernel": "linear kernel on unit-norm features",
        "recursive_error_identity": "passed",
        "orthogonal_error_decomposition": "passed",
        "oracle_coordinate_error_identity": "passed",
        "oracle_reset_local_error_identity": "passed",
        "cumulative_residual_bound": "passed",
        "moment_order_collision": "passed",
        "max_recursive_identity_error": metrics.max_recursive_identity_error,
        "max_coordinate_identity_error": metrics.max_coordinate_identity_error,
        "max_cumulative_bound_violation": (
            metrics.max_cumulative_bound_violation
        ),
    }


def main() -> None:
    """Runs the diagnostic and prints reproducible metadata as JSON."""
    print(json.dumps(run_checks(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
