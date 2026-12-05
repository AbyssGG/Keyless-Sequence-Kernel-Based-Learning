"""Checks a scalar counterexample to variable-order operator inversion.

This research-only diagnostic uses the definitions in NvoFDE Eqs. (4) and
(7). It does not implement a KSKBL candidate or a model training method.
"""

from __future__ import annotations

import mpmath as mp


def integral_branch(base_order: mp.mpf, epsilon: mp.mpf) -> mp.mpf:
    """Evaluates the variable-order integral branch at t=1.

    Args:
        base_order: Constant order a in (0, 1).
        epsilon: Slope in the order function alpha(t) = a + epsilon * t.

    Returns:
        The value of I_0**alpha(1) applied to the variable-order Caputo
        derivative of x(t) = t over [0, 1].
    """
    outer_order = base_order + epsilon

    def integrand(time: mp.mpf) -> mp.mpf:
        inner_order = base_order + epsilon * time
        derivative_value = time ** (1 - inner_order) / mp.gamma(2 - inner_order)
        return (
            (1 - time) ** (outer_order - 1)
            * derivative_value
            / mp.gamma(outer_order)
        )

    return mp.quad(integrand, [0, mp.mpf("0.5"), 1])


def main() -> None:
    """Prints the integral values and finite-difference check."""
    mp.mp.dps = 40
    base_order = mp.mpf("0.5")
    analytic_derivative = -(base_order / 2) * (mp.digamma(2) + mp.mpf("0.5"))

    print("mpmath version:", mp.__version__)
    print("G(0):", mp.nstr(integral_branch(base_order, mp.mpf("0")), 30))
    for step in (mp.mpf("0.01"), mp.mpf("0.001"), mp.mpf("0.0001")):
        positive_value = integral_branch(base_order, step)
        negative_value = integral_branch(base_order, -step)
        estimate = (positive_value - negative_value) / (2 * step)
        print(
            "step:",
            mp.nstr(step, 5),
            "central derivative:",
            mp.nstr(estimate, 25),
        )

    print("analytic derivative:", mp.nstr(analytic_derivative, 25))


if __name__ == "__main__":
    main()
