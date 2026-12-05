"""Checks two equation-level inconsistencies in FRACTAL arXiv v1.

This diagnostic is not a FRACTAL implementation or a KSKBL candidate. It
evaluates the finite-cutoff singular inner product and compares the printed
zero-order-hold coefficient with the coefficient obtained by direct
integration of the stated scalar ODE.
"""

import json
import math


def singular_term_with_cutoff(alpha: float, epsilon: float) -> float:
    """Evaluates the truncated n=k=0 Galerkin singular term.

    Args:
        alpha: Fractional singularity index in (0, 1).
        epsilon: Distance of the upper integration endpoint from 1, in (0, 2).

    Returns:
        The value of alpha * integral[-1, 1-epsilon]
        (1 + eta) * (1 - eta)**(-1 - alpha) d eta.

    Raises:
        ValueError: If alpha or epsilon is outside its stated range.
    """
    if not 0.0 < alpha < 1.0:
        raise ValueError("alpha must be in (0, 1).")
    if not 0.0 < epsilon < 2.0:
        raise ValueError("epsilon must be in (0, 2).")

    lower_endpoint_term = math.pow(epsilon, -alpha)
    upper_endpoint_term = math.pow(2.0, -alpha)
    polynomial_term = math.pow(2.0, 1.0 - alpha) - math.pow(
        epsilon, 1.0 - alpha
    )
    return 2.0 * (lower_endpoint_term - upper_endpoint_term) - (
        alpha / (1.0 - alpha) * polynomial_term
    )


def zoh_input_coefficients(
    eigenvalue: float, step_size: float
) -> dict[str, float]:
    """Compares the printed and directly integrated scalar ZOH coefficients.

    Args:
        eigenvalue: Positive scalar A in dx/dt = -A*x + B*u.
        step_size: Positive zero-order-hold interval.

    Returns:
        A mapping with the direct-integral and printed coefficients for B*u.

    Raises:
        ValueError: If eigenvalue or step_size is not positive.
    """
    if eigenvalue <= 0.0:
        raise ValueError("eigenvalue must be positive.")
    if step_size <= 0.0:
        raise ValueError("step_size must be positive.")

    integrated = -math.expm1(-eigenvalue * step_size) / eigenvalue
    printed = math.expm1(-eigenvalue * step_size) / eigenvalue
    return {"direct_integral": integrated, "main_text": printed}


def main() -> None:
    """Prints a reproducible numerical witness as JSON."""
    alpha = 0.5
    cutoffs = [1e-2, 1e-4, 1e-6]
    results = {
        "source": "arXiv:2605.08833v1",
        "alpha": alpha,
        "truncated_singular_term": {
            str(epsilon): singular_term_with_cutoff(alpha, epsilon)
            for epsilon in cutoffs
        },
        "zoh": zoh_input_coefficients(eigenvalue=1.0, step_size=0.1),
    }
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
