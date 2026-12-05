"""Evaluate a scalar causality witness from Echo's published equations."""

from fractions import Fraction


EPSILON = Fraction(1, 1000)
ETA = Fraction(1)


def scalar_head_output(max_key_norm: Fraction, filter_order: int) -> Fraction:
    """Computes the scalar SKA head output for the documented witness.

    The raw history keys are both one, the raw values are zero and one, and
    the raw query is one. The allowed spectral scale is gamma=1. The function
    computes the head output before the learned output projection.

    Args:
        max_key_norm: Shared sequence maximum used to normalize keys/queries.
        filter_order: Power-filter order, either zero or two.

    Returns:
        The exact rational scalar head output.

    Raises:
        ValueError: If the scale is nonpositive or the filter order is invalid.
    """
    if max_key_norm <= 0:
        raise ValueError("max_key_norm must be positive")
    if filter_order not in (0, 2):
        raise ValueError("filter_order must be zero or two")

    scale_squared = max_key_norm**2
    gram = Fraction(2, 1) / scale_squared + EPSILON
    cross_temporal_covariance = Fraction(1, 1) / scale_squared
    value_key_covariance = Fraction(1, 1) / max_key_norm
    query = Fraction(1, 1) / max_key_norm

    koopman_operator = cross_temporal_covariance / gram
    spectral_norm = abs(koopman_operator)
    normalization_denominator = max(spectral_norm, Fraction(1, 1))
    normalized_operator = koopman_operator / normalization_denominator
    value_readout = value_key_covariance / gram

    return ETA * value_readout * normalized_operator**filter_order * query


def main() -> None:
    """Prints the prefix-only and future-maximum witness values."""
    for filter_order in (0, 2):
        prefix_only = scalar_head_output(Fraction(1, 1), filter_order)
        with_future_maximum = scalar_head_output(Fraction(2, 1), filter_order)
        assert prefix_only != with_future_maximum
        print(
            f"K={filter_order}: m=1 -> {float(prefix_only):.12f}; "
            f"m=2 -> {float(with_future_maximum):.12f}; "
            f"difference -> {float(prefix_only - with_future_maximum):.12f}"
        )


if __name__ == "__main__":
    main()
