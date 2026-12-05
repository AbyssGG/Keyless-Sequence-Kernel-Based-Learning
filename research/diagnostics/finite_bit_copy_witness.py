"""Checks a finite-state copy construction on small exhaustive instances."""

import math
from fractions import Fraction


def suffix_count(length: int, residue: int, modulus: int) -> int:
    """Counts bounded nonnegative integers with a given residue."""
    limit = 1 << length
    if residue >= limit:
        return 0
    return 1 + (limit - 1 - residue) // modulus


def word_probability(word: int, length: int, modulus: int) -> Fraction:
    """Computes copy probability using the residue-state decoder."""
    state = 0
    for position in range(length - 1, -1, -1):
        bit = (word >> position) & 1
        state = (2 * state + bit) % modulus

    probability = Fraction(1)
    for remaining in range(length, 0, -1):
        counts = [
            suffix_count(
                remaining - 1,
                (state - bit * (1 << (remaining - 1))) % modulus,
                modulus,
            )
            for bit in (0, 1)
        ]
        total = suffix_count(remaining, state, modulus)
        assert total > 0
        assert sum(counts) == total
        bit = (word >> (remaining - 1)) & 1
        probability *= Fraction(counts[bit], total)
        state = (state - bit * (1 << (remaining - 1))) % modulus
    return probability


def main() -> None:
    """Checks exact probabilities and mean log loss for small word sizes."""
    cases = 0
    max_error = 0.0
    for length in range(1, 9):
        size = 1 << length
        for modulus in range(1, size + 1):
            losses = []
            for word in range(size):
                probability = word_probability(word, length, modulus)
                count = suffix_count(length, word % modulus, modulus)
                assert probability == Fraction(1, count)
                losses.append(-math.log(float(probability)))
                cases += 1
            quotient, remainder = divmod(size, modulus)
            bound = (
                (modulus - remainder) * quotient * math.log(quotient)
                + remainder * (quotient + 1) * math.log(quotient + 1)
            ) / size
            error = abs(math.fsum(losses) / size - bound)
            assert error < 1e-12
            max_error = max(max_error, error)
    print(f"word/state cases: {cases}")
    print(f"maximum mean log-loss error: {max_error:.3g}")


if __name__ == "__main__":
    main()
