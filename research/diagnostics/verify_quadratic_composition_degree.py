"""Checks degree growth for a scalar quadratic state transition."""

from collections.abc import Sequence


def _square_polynomial(coefficients: Sequence[int]) -> list[int]:
    """Returns the exact coefficient list for a squared polynomial."""
    squared = [0] * (2 * len(coefficients) - 1)
    for left_index, left_value in enumerate(coefficients):
        for right_index, right_value in enumerate(coefficients):
            squared[left_index + right_index] += left_value * right_value
    return squared


def _apply_transition(coefficients: Sequence[int], token: int) -> list[int]:
    """Applies P(c) -> token + P(c)^2 using exact integer arithmetic."""
    updated = _square_polynomial(coefficients)
    updated[0] += token
    return updated


def main() -> None:
    """Prints and verifies degree and leading coefficient for each prefix."""
    coefficients = [0, 1]
    tokens = (2, -1, 3, 0, -2, 5, 1, -4)

    print("updates,degree,leading_coefficient")
    for update_count in range(len(tokens) + 1):
        degree = len(coefficients) - 1
        leading_coefficient = coefficients[-1]
        expected_degree = 2**update_count
        if degree != expected_degree or leading_coefficient != 1:
            raise AssertionError(
                "Unexpected composed polynomial at "
                f"update {update_count}: degree={degree}, "
                f"leading_coefficient={leading_coefficient}."
            )
        print(f"{update_count},{degree},{leading_coefficient}")
        if update_count < len(tokens):
            coefficients = _apply_transition(
                coefficients, tokens[update_count]
            )


if __name__ == "__main__":
    main()
