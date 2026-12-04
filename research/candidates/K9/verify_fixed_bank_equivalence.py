"""Check a fixed-mode state rescaling used in the K9 audit.

This isolated NumPy diagnostic does not implement a KSKBL core and cannot
establish algorithmic originality.
"""

from __future__ import annotations

import json

import numpy as np


def verify_fixed_bank_equivalence() -> dict[str, float]:
    """Checks the K9-to-fixed-mode-bank coordinate identity numerically.

    Returns:
        Maximum state and output errors, plus the smallest eigenvalue of a
        finite Gram matrix constructed from K9 prefix features.
    """
    mode_rates = np.array([0.21, 0.57, 0.83], dtype=np.float64)
    write_weights = np.array([0.4, 0.17, 0.23], dtype=np.float64)
    read_weights = np.array([0.3, 0.8, 0.45], dtype=np.float64)
    mixture_weights = read_weights * write_weights
    coordinate_scale = np.sqrt(mixture_weights) / write_weights

    random_generator = np.random.default_rng(19)
    inputs = random_generator.normal(size=(17, 2, 5))
    frac_state = np.zeros((mode_rates.size, 2, 5), dtype=np.float64)
    k9_state = np.zeros_like(frac_state)
    max_state_error = 0.0
    max_output_error = 0.0

    for token in inputs:
        frac_state = (
            mode_rates[:, None, None] * frac_state
            + write_weights[:, None, None] * token[None, :, :]
        )
        k9_state = (
            mode_rates[:, None, None] * k9_state
            + np.sqrt(mixture_weights)[:, None, None] * token[None, :, :]
        )

        expected_state = coordinate_scale[:, None, None] * frac_state
        frac_output = np.einsum("m,mbd->bd", read_weights, frac_state)
        k9_output = np.einsum("m,mbd->bd", np.sqrt(mixture_weights), k9_state)
        max_state_error = max(
            max_state_error, float(np.max(np.abs(expected_state - k9_state)))
        )
        max_output_error = max(
            max_output_error, float(np.max(np.abs(frac_output - k9_output)))
        )

    prefix_features = []
    for sequence in inputs[:, 0, :]:
        state = np.zeros((mode_rates.size, sequence.size), dtype=np.float64)
        for token in sequence:
            state = mode_rates[:, None] * state + np.sqrt(
                mixture_weights
            )[:, None] * token
            prefix_features.append(state.reshape(-1).copy())

    feature_matrix = np.stack(prefix_features)
    gram_matrix = feature_matrix @ feature_matrix.T
    gram_matrix = (gram_matrix + gram_matrix.T) / 2.0
    minimum_gram_eigenvalue = float(np.linalg.eigvalsh(gram_matrix)[0])

    np.testing.assert_allclose(max_state_error, 0.0, atol=1e-12)
    np.testing.assert_allclose(max_output_error, 0.0, atol=1e-12)
    if minimum_gram_eigenvalue < -1e-10:
        raise AssertionError(
            "The computed feature Gram matrix is not positive semidefinite."
        )

    return {
        "max_state_error": max_state_error,
        "max_output_error": max_output_error,
        "minimum_gram_eigenvalue": minimum_gram_eigenvalue,
    }


if __name__ == "__main__":
    print(json.dumps(verify_fixed_bank_equivalence(), sort_keys=True))
