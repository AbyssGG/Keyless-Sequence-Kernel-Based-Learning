"""Checks the algebraic identity behind a two-factor causal read.

This diagnostic does not implement or validate a KSKBL candidate. It only
compares direct pairwise scores with their lifted-state and tensor-state
representations.
"""

import unittest

import numpy as np


class FactorizedAttentionIdentityTest(unittest.TestCase):
    """Verifies equivalent forms of a two-factor causal score."""

    def test_lifted_and_tensor_states_match_direct_causal_read(self) -> None:
        """Checks direct, Kronecker-lifted, and tensor contractions."""
        rng = np.random.default_rng(11)
        length, first_width, second_width, value_width = 7, 3, 4, 5

        query_first = rng.standard_normal((length, first_width))
        query_second = rng.standard_normal((length, second_width))
        key_first = rng.standard_normal((length, first_width))
        key_second = rng.standard_normal((length, second_width))
        values = rng.standard_normal((length, value_width))

        first_scores = query_first @ key_first.T
        second_scores = query_second @ key_second.T
        direct_scores = first_scores * second_scores
        causal_scores = np.tril(direct_scores)
        direct_outputs = causal_scores @ values

        query_lift = np.einsum(
            "na,ne->nae", query_first, query_second
        ).reshape(length, first_width * second_width)
        key_lift = np.einsum("na,ne->nae", key_first, key_second).reshape(
            length, first_width * second_width
        )
        lifted_writes = np.einsum("nl,nv->nlv", key_lift, values)
        lifted_states = np.cumsum(lifted_writes, axis=0)
        lifted_outputs = np.einsum("nl,nlv->nv", query_lift, lifted_states)

        tensor_writes = np.einsum(
            "na,ne,nv->naev", key_first, key_second, values
        )
        tensor_states = np.cumsum(tensor_writes, axis=0)
        tensor_outputs = np.einsum(
            "na,ne,naev->nv", query_first, query_second, tensor_states
        )

        np.testing.assert_allclose(
            lifted_states,
            tensor_states.reshape(
                length, first_width * second_width, value_width
            ),
            rtol=1e-12,
            atol=1e-12,
        )
        np.testing.assert_allclose(
            direct_outputs, lifted_outputs, rtol=1e-12, atol=1e-12
        )
        np.testing.assert_allclose(
            direct_outputs, tensor_outputs, rtol=1e-12, atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()
