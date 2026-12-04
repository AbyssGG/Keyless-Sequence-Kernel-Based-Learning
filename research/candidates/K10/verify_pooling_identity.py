"""Check identities for the rejected K10 weighted-pooling screen.

This diagnostic is not a KSKBL implementation or an originality test.
"""

from __future__ import annotations

import numpy as np


def _state(
    scores: np.ndarray, values: np.ndarray
) -> tuple[float, float, np.ndarray]:
    """Returns stable sufficient statistics for a nonempty weighted pool."""
    maximum = float(np.max(scores))
    weights = np.exp(scores - maximum)
    normalizer = float(np.sum(weights))
    numerator = np.sum(weights[:, np.newaxis] * values, axis=0)
    return maximum, normalizer, numerator


def _merge(
    left: tuple[float, float, np.ndarray],
    right: tuple[float, float, np.ndarray],
) -> tuple[float, float, np.ndarray]:
    """Combines two nonempty stable weighted-pooling states."""
    left_max, left_norm, left_num = left
    right_max, right_norm, right_num = right
    maximum = max(left_max, right_max)
    left_scale = np.exp(left_max - maximum)
    right_scale = np.exp(right_max - maximum)
    normalizer = left_scale * left_norm + right_scale * right_norm
    numerator = left_scale * left_num + right_scale * right_num
    return maximum, float(normalizer), numerator


def _stream(
    scores: np.ndarray, values: np.ndarray
) -> tuple[float, float, np.ndarray]:
    """Updates the stable sufficient statistics one item at a time."""
    maximum = -np.inf
    normalizer = 0.0
    numerator = np.zeros(values.shape[1], dtype=np.float64)

    for score, value in zip(scores, values):
        next_maximum = max(maximum, float(score))
        old_scale = 0.0 if normalizer == 0.0 else np.exp(maximum - next_maximum)
        new_weight = np.exp(float(score) - next_maximum)
        normalizer = old_scale * normalizer + new_weight
        numerator = old_scale * numerator + new_weight * value
        maximum = next_maximum

    return maximum, normalizer, numerator


def _pooled(state: tuple[float, float, np.ndarray]) -> np.ndarray:
    """Returns the normalized weighted mean represented by a state."""
    _, normalizer, numerator = state
    return numerator / normalizer


def main() -> None:
    """Checks direct, streaming, chunked, and permutation identities."""
    generator = np.random.default_rng(20261205)
    scores = generator.normal(size=37) * 40.0
    values = generator.normal(size=(37, 11))

    direct_state = _state(scores, values)
    streamed_state = _stream(scores, values)
    left_state = _state(scores[:13], values[:13])
    middle_state = _state(scores[13:29], values[13:29])
    right_state = _state(scores[29:], values[29:])

    left_associated = _merge(_merge(left_state, middle_state), right_state)
    right_associated = _merge(left_state, _merge(middle_state, right_state))
    permuted_indices = generator.permutation(scores.shape[0])
    permuted_state = _state(scores[permuted_indices], values[permuted_indices])

    errors = {
        "streaming": float(
            np.max(np.abs(_pooled(direct_state) - _pooled(streamed_state)))
        ),
        "chunked": float(
            np.max(np.abs(_pooled(direct_state) - _pooled(left_associated)))
        ),
        "associativity": float(
            np.max(np.abs(_pooled(left_associated) - _pooled(right_associated)))
        ),
        "permutation": float(
            np.max(np.abs(_pooled(direct_state) - _pooled(permuted_state)))
        ),
    }

    for name, error in errors.items():
        print(f"{name}_max_abs_error={error:.17g}")
        assert error < 1e-12, f"{name} identity failed: {error}"

    assert 1.0 <= direct_state[1] <= scores.shape[0]
    print(f"normalizer_bounds=[1,{scores.shape[0]}]")


if __name__ == "__main__":
    main()
