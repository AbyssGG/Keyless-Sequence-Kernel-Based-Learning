"""Exact finite witness for predictive-law state capacity."""

from __future__ import annotations

from fractions import Fraction


def point_mass_minimax_total_variation_error(
    num_laws: int,
    num_states: int,
) -> Fraction:
    """Returns the exact minimax error for finitely many point-mass laws.

    Each law is a point mass on a distinct outcome. A deterministic encoder
    assigns laws to at most `num_states` states, and each state decodes to an
    arbitrary probability distribution. The objective is worst-case total
    variation error over the laws.

    Args:
        num_laws: Number of distinct deterministic future laws.
        num_states: Maximum number of encoder states.

    Returns:
        The minimum achievable worst-case total variation error.

    Raises:
        ValueError: If either count is less than one.
    """
    if num_laws < 1:
        raise ValueError("num_laws must be at least one")
    if num_states < 1:
        raise ValueError("num_states must be at least one")
    if num_states >= num_laws:
        return Fraction(0, 1)

    largest_cluster_size = (num_laws + num_states - 1) // num_states
    return Fraction(largest_cluster_size - 1, largest_cluster_size)
