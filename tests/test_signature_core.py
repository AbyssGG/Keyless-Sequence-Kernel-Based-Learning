"""Correctness checks for the attributed truncated-signature baseline."""

import math

import torch

from kskbl.core import TruncatedSignatureCore
from kskbl.state import KSKBLState


def test_single_increment_matches_tensor_exponential() -> None:
    """One straight segment has tensor-exponential signature levels."""
    core = TruncatedSignatureCore(path_dim=2, depth=3).double()
    increment = torch.tensor([[1.5, -0.5]], dtype=torch.double)
    initial_state = core.init_state(1, dtype=torch.double)

    _, state = core.step(increment, initial_state)
    expected_levels = [torch.ones(1, 1, dtype=torch.double)]
    power = increment
    for level in range(1, 4):
        if level > 1:
            power = torch.einsum(
                "bi,bj->bij",
                power,
                increment,
            ).reshape(1, -1)
        expected_levels.append(power / math.factorial(level))

    for actual, expected in zip(state.levels, expected_levels, strict=True):
        torch.testing.assert_close(actual, expected)


def test_chunked_and_step_execution_match_full_sequence() -> None:
    """Streaming and chunked execution preserve the full recurrence."""
    core = TruncatedSignatureCore(path_dim=2, depth=2).double()
    increments = torch.randn(2, 7, 2, dtype=torch.double)
    full_features, full_state = core(increments)

    state = core.init_state(2, dtype=torch.double)
    chunks = []
    for start, end in ((0, 2), (2, 5), (5, 7)):
        chunk_features, state = core.forward_chunk(
            increments[:, start:end],
            state,
        )
        chunks.append(chunk_features)

    step_state = core.init_state(2, dtype=torch.double)
    step_features = []
    for increment in increments.unbind(dim=1):
        features, step_state = core.step(increment, step_state)
        step_features.append(features)

    torch.testing.assert_close(
        torch.cat(chunks, dim=1),
        full_features,
    )
    torch.testing.assert_close(state.levels[-1], full_state.levels[-1])
    torch.testing.assert_close(
        torch.stack(step_features, dim=1),
        full_features,
    )


def test_chunk_combine_is_associative_and_matches_streaming() -> None:
    """The truncated Chen product composes chunk states associatively."""
    core = TruncatedSignatureCore(path_dim=2, depth=3).double()
    increments = torch.randn(1, 6, 2, dtype=torch.double)
    chunk_states = []
    for start, end in ((0, 2), (2, 4), (4, 6)):
        _, state = core(increments[:, start:end])
        chunk_states.append(state)

    left_associated = core.combine(
        core.combine(chunk_states[0], chunk_states[1]),
        chunk_states[2],
    )
    right_associated = core.combine(
        chunk_states[0],
        core.combine(chunk_states[1], chunk_states[2]),
    )
    _, full_state = core(increments)

    for left, right, full in zip(
        left_associated.levels,
        right_associated.levels,
        full_state.levels,
        strict=True,
    ):
        torch.testing.assert_close(left, right)
        torch.testing.assert_close(left, full)


def test_future_inputs_do_not_change_past_features() -> None:
    """A later increment cannot change any already emitted prefix feature."""
    core = TruncatedSignatureCore(path_dim=3, depth=2)
    increments = torch.randn(2, 6, 3)
    changed = increments.clone()
    changed[:, 4:] += 20.0

    features, _ = core(increments)
    changed_features, _ = core(changed)

    torch.testing.assert_close(features[:, :4], changed_features[:, :4])


def test_feature_gram_matrix_is_positive_semidefinite() -> None:
    """The explicit finite feature map induces a PSD Gram matrix."""
    core = TruncatedSignatureCore(path_dim=2, depth=3).double()
    paths = torch.randn(5, 4, 2, dtype=torch.double)
    prefix_features, _ = core(paths)
    final_features = prefix_features[:, -1]
    gram = final_features @ final_features.T

    assert torch.allclose(gram, gram.T, atol=1e-12, rtol=1e-12)
    assert torch.linalg.eigvalsh(gram).min() >= -1e-10


def test_ordered_paths_can_have_distinct_signature_features() -> None:
    """Two orders of the same increments differ at signature level two."""
    core = TruncatedSignatureCore(path_dim=2, depth=2).double()
    first = torch.tensor([[[1.0, 0.0], [0.0, 1.0]]], dtype=torch.double)
    second = torch.tensor([[[0.0, 1.0], [1.0, 0.0]]], dtype=torch.double)

    first_features, _ = core(first)
    second_features, _ = core(second)

    assert not torch.allclose(first_features[:, -1], second_features[:, -1])


def test_masked_positions_leave_state_unchanged() -> None:
    """False mask entries act as empty path segments."""
    core = TruncatedSignatureCore(path_dim=2, depth=2)
    increments = torch.randn(2, 4, 2)
    mask = torch.tensor(
        [[True, True, False, False], [True, False, True, False]]
    )
    masked_features, masked_state = core(increments, mask=mask)

    for batch_index in range(2):
        compact, compact_state = core(
            increments[batch_index, mask[batch_index]].unsqueeze(0)
        )
        torch.testing.assert_close(
            masked_features[batch_index, mask[batch_index]],
            compact[0],
        )
        for actual, expected in zip(
            (level[batch_index] for level in masked_state.levels),
            (level[0] for level in compact_state.levels),
            strict=True,
        ):
            torch.testing.assert_close(actual, expected)


def test_empty_chunk_preserves_state() -> None:
    """An empty chunk emits no feature and leaves a supplied state unchanged."""
    core = TruncatedSignatureCore(path_dim=2, depth=2)
    initial_state = core.init_state(3)
    empty = torch.empty(3, 0, 2)

    features, final_state = core.forward_chunk(empty, initial_state)

    assert features.shape == (3, 0, core.feature_size)
    for initial, final in zip(
        initial_state.levels,
        final_state.levels,
        strict=True,
    ):
        torch.testing.assert_close(final, initial)


def test_zero_increments_preserve_the_identity_signature() -> None:
    """Zero-length path segments leave every signature level unchanged."""
    core = TruncatedSignatureCore(path_dim=3, depth=3)
    increments = torch.zeros(2, 4, 3)

    features, final_state = core(increments)

    expected = core.init_state(2)
    for actual, identity in zip(
        final_state.levels,
        expected.levels,
        strict=True,
    ):
        torch.testing.assert_close(actual, identity)
    torch.testing.assert_close(
        features[..., 0],
        torch.ones(2, 4),
    )
    torch.testing.assert_close(
        features[..., 1:],
        torch.zeros(2, 4, core.feature_size - 1),
    )


def test_gradcheck_for_recurrent_features() -> None:
    """The polynomial recurrence supports PyTorch automatic differentiation."""
    core = TruncatedSignatureCore(path_dim=2, depth=2).double()
    increments = torch.randn(1, 3, 2, dtype=torch.double, requires_grad=True)

    assert torch.autograd.gradcheck(
        lambda values: core(values)[0],
        (increments,),
    )


def test_state_rejects_incompatible_feature_levels() -> None:
    """State validation rejects a level width from another path dimension."""
    core = TruncatedSignatureCore(path_dim=2, depth=1)
    invalid_state = KSKBLState(
        (
            torch.ones(1, 1),
            torch.zeros(1, 3),
        )
    )

    try:
        core.step(torch.ones(1, 2), invalid_state)
    except ValueError as error:
        assert "incompatible shape" in str(error)
    else:
        raise AssertionError("Expected invalid signature state to fail.")
