"""Tests for the rejected K2 finite-state capacity witness."""

from __future__ import annotations

from fractions import Fraction
from itertools import product

import pytest

from research.candidates.K2.finite_state_capacity_witness import (
    point_mass_minimax_total_variation_error,
)


@pytest.mark.parametrize(
    ("num_laws", "num_states", "expected_error"),
    (
        (3, 2, Fraction(1, 2)),
        (5, 2, Fraction(2, 3)),
        (5, 3, Fraction(1, 2)),
        (4, 4, Fraction(0, 1)),
        (2, 5, Fraction(0, 1)),
    ),
)
def test_point_mass_minimax_error_matches_balanced_partition(
    num_laws: int,
    num_states: int,
    expected_error: Fraction,
) -> None:
    """Balanced state assignments attain the derived exact radius."""
    assert (
        point_mass_minimax_total_variation_error(num_laws, num_states)
        == expected_error
    )


@pytest.mark.parametrize("num_laws", range(1, 7))
def test_closed_form_matches_exhaustive_small_partitions(
    num_laws: int,
) -> None:
    """Checks the cluster-size term against all small state assignments.

    For a cluster of size s, the analytic minimax TV radius is (s - 1) / s.
    This enumeration independently checks the minimum possible largest
    cluster size; it does not numerically optimize the decoder distribution.
    """
    for num_states in range(1, num_laws + 1):
        best_largest_cluster = num_laws
        for assignment in product(range(num_states), repeat=num_laws):
            largest_cluster = max(
                assignment.count(state_id) for state_id in range(num_states)
            )
            best_largest_cluster = min(
                best_largest_cluster,
                largest_cluster,
            )

        expected_error = Fraction(
            best_largest_cluster - 1,
            best_largest_cluster,
        )
        assert (
            point_mass_minimax_total_variation_error(
                num_laws,
                num_states,
            )
            == expected_error
        )


@pytest.mark.parametrize(
    ("num_laws", "num_states"),
    ((0, 1), (1, 0), (-1, 2), (2, -1)),
)
def test_point_mass_witness_rejects_nonpositive_counts(
    num_laws: int,
    num_states: int,
) -> None:
    """The finite witness requires positive law and state counts."""
    with pytest.raises(ValueError):
        point_mass_minimax_total_variation_error(num_laws, num_states)
