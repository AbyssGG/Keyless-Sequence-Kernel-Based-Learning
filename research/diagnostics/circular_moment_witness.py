"""Checks K15 moment closure and a restricted count-filter control."""

import numpy as np


def normalized_moments(
    density: np.ndarray, angles: np.ndarray, maximum_order: int
) -> np.ndarray:
    """Returns moments E[exp(i k theta)] for orders -K through K."""
    normalizer = np.mean(density)
    orders = np.arange(-maximum_order, maximum_order + 1)
    basis = np.exp(1j * orders[:, None] * angles[None, :])
    moments = np.mean(basis * density[None, :], axis=1) / normalizer
    return np.asarray(moments, dtype=np.complex128)


def prior_moment_error(
    order: int, angles: np.ndarray, amplitude: float
) -> float:
    """Returns the retained-moment discrepancy before the observation."""
    harmonic = order + 2
    prior_plus = 1.0 + 2.0 * amplitude * np.cos(harmonic * angles)
    prior_minus = 1.0 - 2.0 * amplitude * np.cos(harmonic * angles)
    prior_difference = normalized_moments(
        prior_plus, angles, order
    ) - normalized_moments(prior_minus, angles, order)
    return float(np.max(np.abs(prior_difference)))


def posterior_moment_difference(
    order: int,
    angles: np.ndarray,
    epsilon: float,
    amplitude: float,
) -> complex:
    """Returns the order-k posterior moment difference after x=+1."""
    harmonic = order + 2
    prior_plus = 1.0 + 2.0 * amplitude * np.cos(harmonic * angles)
    prior_minus = 1.0 - 2.0 * amplitude * np.cos(harmonic * angles)
    likelihood = 1.0 + epsilon * np.cos(2.0 * angles)
    posterior_difference = normalized_moments(
        prior_plus * likelihood, angles, order
    ) - normalized_moments(prior_minus * likelihood, angles, order)
    return complex(posterior_difference[2 * order])


def check_order(
    order: int,
    angles: np.ndarray,
    epsilon: float,
    amplitude: float,
) -> float:
    """Checks one retained Fourier order and returns its maximum error."""
    prior_error = prior_moment_error(order, angles, amplitude)
    observed_difference = posterior_moment_difference(
        order, angles, epsilon, amplitude
    )
    expected_difference = epsilon * amplitude
    update_error = abs(observed_difference - expected_difference)
    maximum_error = max(prior_error, update_error)

    assert prior_error < 1e-12
    assert update_error < 1e-12

    if order == 2:
        expected_prediction_difference = 0.5 * epsilon**2 * amplitude
        prediction_error = abs(
            0.5 * epsilon * observed_difference.real
            - expected_prediction_difference
        )
        assert prediction_error < 1e-12
        maximum_error = max(maximum_error, prediction_error)

    return maximum_error


def history_likelihood(
    length: int, word: int, cosine: np.ndarray, epsilon: float
) -> tuple[np.ndarray, int]:
    """Builds the likelihood product and counts positive observations."""
    likelihood = np.ones_like(cosine)
    positive_count = 0
    for position in range(length):
        bit = (word >> position) & 1
        symbol = 2 * bit - 1
        likelihood *= 1.0 + symbol * epsilon * cosine
        positive_count += bit
    return likelihood, positive_count


def count_normalizer(
    positive_count: int,
    negative_count: int,
    cosine: np.ndarray,
    epsilon: float,
) -> float:
    """Computes the uniform-prior likelihood normalizer for two counts."""
    likelihood = (1.0 + epsilon * cosine) ** positive_count
    likelihood *= (1.0 - epsilon * cosine) ** negative_count
    return float(np.mean(likelihood))


def check_count_history(
    length: int,
    word: int,
    angles: np.ndarray,
    epsilon: float,
) -> float:
    """Checks the exact count filter for one reachable binary history."""
    cosine = np.cos(2.0 * angles)
    observed_likelihood, positive_count = history_likelihood(
        length, word, cosine, epsilon
    )
    negative_count = length - positive_count
    count_likelihood = (1.0 + epsilon * cosine) ** positive_count
    count_likelihood *= (1.0 - epsilon * cosine) ** negative_count
    likelihood_error = float(
        np.max(np.abs(observed_likelihood - count_likelihood))
    )

    observed_normalizer = float(np.mean(observed_likelihood))
    probability_from_history = (
        0.5
        * np.mean(observed_likelihood * (1.0 + epsilon * cosine))
        / observed_normalizer
    )
    probability_from_counts = (
        0.5
        * count_normalizer(positive_count + 1, negative_count, cosine, epsilon)
        / count_normalizer(positive_count, negative_count, cosine, epsilon)
    )
    prediction_error = float(
        abs(probability_from_history - probability_from_counts)
    )
    assert likelihood_error < 1e-12
    assert prediction_error < 1e-12
    return max(likelihood_error, prediction_error)


def check_uniform_count_filter(
    angles: np.ndarray, epsilon: float
) -> tuple[int, float]:
    """Checks the restricted count filter on all short binary histories."""
    cases = 0
    maximum_error = 0.0
    for length in range(9):
        for word in range(1 << length):
            error = check_count_history(length, word, angles, epsilon)
            maximum_error = max(maximum_error, error)
            cases += 1
    return cases, maximum_error


def main() -> None:
    """Checks the K15 counterexample and short uniform-prior histories."""
    epsilon = 0.31
    amplitude = 0.4
    sample_count = 4096
    angles = 2.0 * np.pi * np.arange(sample_count) / sample_count
    maximum_error = max(
        check_order(order, angles, epsilon, amplitude) for order in range(2, 9)
    )
    count_cases, count_error = check_uniform_count_filter(angles, epsilon)

    print("orders checked: 2 through 8")
    print(f"maximum absolute error: {maximum_error:.3g}")
    print(f"uniform-prior histories checked: {count_cases}")
    print(f"maximum count-filter error: {count_error:.3g}")


if __name__ == "__main__":
    main()
