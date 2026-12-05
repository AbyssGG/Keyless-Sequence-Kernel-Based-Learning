"""Checks the elementary likelihood identity for a discrete renewal model.

This diagnostic is not a KSKBL implementation or an originality test. It
compares interval probabilities with their discrete-hazard factorization and
checks the age trace for several completed intervals.
"""

import json
import math
from collections.abc import Sequence


def hazard(probabilities: Sequence[float], interval: int) -> float:
    """Returns the discrete hazard at an interarrival interval.

    Args:
        probabilities: Probabilities for consecutive positive integer
            interarrival times. The values must sum to one.
        interval: Positive one-based interarrival time.

    Returns:
        The probability of renewal at `interval`, conditioned on survival
        through all preceding intervals.

    Raises:
        ValueError: If probabilities are invalid, the interval is out of range,
            or the at-risk mass is zero.
    """
    if any(
        not math.isfinite(probability) or probability < 0.0
        for probability in probabilities
    ):
        raise ValueError("probabilities must be finite and nonnegative.")
    if not math.isclose(math.fsum(probabilities), 1.0, abs_tol=1e-12):
        raise ValueError("probabilities must sum to one.")
    if interval < 1 or interval > len(probabilities):
        raise ValueError("interval must index the probability sequence.")

    at_risk_mass = math.fsum(probabilities[interval - 1 :])
    if at_risk_mass <= 0.0:
        raise ValueError("at-risk probability mass must be positive.")
    return probabilities[interval - 1] / at_risk_mass


def reconstruct_interval_probability(
    probabilities: Sequence[float], interval: int
) -> float:
    """Reconstructs an interarrival probability from its hazards.

    Args:
        probabilities: Probabilities for consecutive positive integer
            interarrival times.
        interval: Positive one-based interarrival time.

    Returns:
        The product of survival hazards before `interval` and the event
        hazard at `interval`.
    """
    survival_probability = 1.0
    for age in range(interval):
        current_hazard = hazard(probabilities, age + 1)
        if age + 1 == interval:
            return survival_probability * current_hazard
        survival_probability *= 1.0 - current_hazard
    raise AssertionError("The interval loop must return a probability.")


def age_trace(intervals: Sequence[int]) -> list[int]:
    """Returns the age before each observation in completed intervals.

    Args:
        intervals: Positive interarrival lengths.

    Returns:
        The causal age at each step, starting immediately after a renewal.
    """
    ages = []
    age = 0
    for interval in intervals:
        if interval < 1:
            raise ValueError("interarrival lengths must be positive.")
        for offset in range(interval):
            event = int(offset + 1 == interval)
            ages.append(age)
            age = (1 - event) * (age + 1)
    return ages


def main() -> None:
    """Prints deterministic identity-check results as JSON."""
    probabilities = (0.1, 0.2, 0.3, 0.4)
    reconstructed = [
        reconstruct_interval_probability(probabilities, interval)
        for interval in range(1, len(probabilities) + 1)
    ]
    maximum_error = max(
        abs(actual - expected)
        for actual, expected in zip(reconstructed, probabilities)
    )
    expected_ages = [0, 1, 0, 1, 2, 3, 0]
    observed_ages = age_trace((2, 4, 1))

    if maximum_error > 1e-12:
        raise AssertionError("The hazard factorization exceeded tolerance.")
    if observed_ages != expected_ages:
        raise AssertionError("The renewal-age trace did not match expectation.")

    print(
        json.dumps(
            {
                "duration_probabilities": probabilities,
                "reconstructed_probabilities": reconstructed,
                "maximum_absolute_error": maximum_error,
                "intervals": [2, 4, 1],
                "age_trace": observed_ages,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
