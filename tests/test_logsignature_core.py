"""Correctness checks for the attributed step-two log-signature variant."""

# Parallel tests intentionally compare shared invariants across feature maps.
# pylint: disable=duplicate-code

import pytest
import torch

from kskbl import LogSignatureCore, TruncatedSignatureCore


def test_log_signature_matches_tensor_log_of_signature() -> None:
    """The recurrence matches log(S) at depth two in the Lyndon basis."""
    path_dim = 3
    signature_core = TruncatedSignatureCore(path_dim=path_dim, depth=2).double()
    log_core = LogSignatureCore(path_dim=path_dim).double()
    increments = torch.randn(2, 5, path_dim, dtype=torch.double)

    _, signature_state = signature_core(increments)
    _, log_state = log_core(increments)
    first_level = signature_state.levels[1]
    second_log_tensor = signature_state.levels[2] - 0.5 * torch.einsum(
        "bi,bj->bij",
        first_level,
        first_level,
    ).reshape(2, path_dim**2)
    second_log_tensor = second_log_tensor.reshape(2, path_dim, path_dim)
    pairs = torch.triu_indices(path_dim, path_dim, offset=1)
    expected_second = second_log_tensor[:, pairs[0], pairs[1]]

    torch.testing.assert_close(log_state.first_level, first_level)
    torch.testing.assert_close(log_state.second_level, expected_second)


def test_log_signature_reconstructs_depth_two_signature_state() -> None:
    """The compact state contains enough information to recover S through 2."""
    path_dim = 4
    signature_core = TruncatedSignatureCore(path_dim=path_dim, depth=2).double()
    log_core = LogSignatureCore(path_dim=path_dim).double()
    increments = torch.randn(2, 4, path_dim, dtype=torch.double)

    _, signature_state = signature_core(increments)
    _, log_state = log_core(increments)
    first_level = log_state.first_level
    reconstructed_log_tensor = torch.zeros_like(
        signature_state.levels[2].reshape(2, path_dim, path_dim)
    )
    pairs = torch.triu_indices(path_dim, path_dim, offset=1)
    reconstructed_log_tensor[:, pairs[0], pairs[1]] = log_state.second_level
    reconstructed_log_tensor[:, pairs[1], pairs[0]] = -log_state.second_level
    reconstructed_second = (
        0.5 * torch.einsum("bi,bj->bij", first_level, first_level)
        + reconstructed_log_tensor
    ).reshape(2, path_dim**2)

    torch.testing.assert_close(
        reconstructed_second,
        signature_state.levels[2],
    )


def test_chunked_step_and_bch_composition_agree() -> None:
    """Streaming and associative chunk composition match full evaluation."""
    core = LogSignatureCore(path_dim=3).double()
    increments = torch.randn(2, 7, 3, dtype=torch.double)
    full_features, full_state = core(increments)

    state = core.init_state(2, dtype=torch.double)
    chunk_features = []
    chunk_states = []
    for start, end in ((0, 2), (2, 5), (5, 7)):
        features, state = core.forward_chunk(increments[:, start:end], state)
        chunk_features.append(features)
        _, chunk_state = core(increments[:, start:end])
        chunk_states.append(chunk_state)

    left_associated = core.combine(
        core.combine(chunk_states[0], chunk_states[1]),
        chunk_states[2],
    )
    right_associated = core.combine(
        chunk_states[0],
        core.combine(chunk_states[1], chunk_states[2]),
    )
    torch.testing.assert_close(
        torch.cat(chunk_features, dim=1),
        full_features,
    )
    for actual, expected in zip(
        left_associated.__dict__.values(),
        right_associated.__dict__.values(),
        strict=True,
    ):
        torch.testing.assert_close(actual, expected)
    for actual, expected in zip(
        state.__dict__.values(),
        full_state.__dict__.values(),
        strict=True,
    ):
        torch.testing.assert_close(actual, expected)


def test_log_signature_kernel_is_positive_semidefinite() -> None:
    """The explicit log-signature features induce a PSD Gram matrix."""
    core = LogSignatureCore(path_dim=3).double()
    increments = torch.randn(6, 4, 3, dtype=torch.double)
    features, _ = core(increments)
    gram = features[:, -1] @ features[:, -1].T

    assert torch.allclose(gram, gram.T, atol=1e-12, rtol=1e-12)
    assert torch.linalg.eigvalsh(gram).min() >= -1e-10


def test_masked_and_zero_increments_preserve_the_state() -> None:
    """Empty path segments do not change either log-signature level."""
    core = LogSignatureCore(path_dim=3)
    increments = torch.randn(2, 4, 3)
    mask = torch.tensor(
        [[True, False, True, False], [True, True, False, False]]
    )
    masked_features, masked_state = core(increments, mask=mask)
    _, zero_state = core(torch.zeros_like(increments))
    identity = core.init_state(2)

    for actual, expected in zip(
        zero_state.__dict__.values(),
        identity.__dict__.values(),
        strict=True,
    ):
        torch.testing.assert_close(actual, expected)
    for batch_index in range(2):
        compact, compact_state = core(
            increments[batch_index, mask[batch_index]].unsqueeze(0)
        )
        torch.testing.assert_close(
            masked_features[batch_index, mask[batch_index]],
            compact[0],
        )
        for actual, expected in zip(
            (
                value[batch_index : batch_index + 1]
                for value in masked_state.__dict__.values()
            ),
            compact_state.__dict__.values(),
            strict=True,
        ):
            torch.testing.assert_close(actual, expected)


def test_one_dimensional_path_has_no_second_lie_level() -> None:
    """The degree-two free-Lie space is empty for one input channel."""
    core = LogSignatureCore(path_dim=1)
    features, state = core(torch.tensor([[[1.0], [2.0]]]))

    assert core.feature_size == 2
    assert state.second_level.shape == (1, 0)
    torch.testing.assert_close(features[0, -1], torch.tensor([1.0, 3.0]))


def test_gradcheck_for_log_signature_recurrence() -> None:
    """The BCH recurrence supports PyTorch automatic differentiation."""
    core = LogSignatureCore(path_dim=3).double()
    increments = torch.randn(
        1,
        3,
        3,
        dtype=torch.double,
        requires_grad=True,
    )

    assert torch.autograd.gradcheck(
        lambda values: core(values)[0],
        (increments,),
    )


def test_invalid_path_dimension_is_rejected() -> None:
    """The compact feature core requires a positive path dimension."""
    with pytest.raises(ValueError, match="path_dim"):
        LogSignatureCore(path_dim=0)
