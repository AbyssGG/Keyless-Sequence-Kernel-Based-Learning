"""Correctness checks for the rejected K0 diagnostic recurrence."""

import io
from typing import cast

import pytest
import torch

from kskbl.candidates.constant_decay import ConstantDecayFilter


def _outputs_state_and_gradients(
    module: ConstantDecayFilter,
    inputs: torch.Tensor,
    chunk_ranges: tuple[tuple[int, int], ...] | None = None,
) -> tuple[torch.Tensor, torch.Tensor, tuple[torch.Tensor, ...]]:
    """Compute sequence results and gradients, optionally using chunks."""
    if chunk_ranges is None:
        outputs, state = module(inputs)
    else:
        state = module.init_state(
            batch_size=inputs.shape[0],
            dtype=inputs.dtype,
            device=inputs.device,
        )
        chunk_outputs = []
        for start, end in chunk_ranges:
            chunk, state = module.forward_chunk(inputs[:, start:end], state)
            chunk_outputs.append(chunk)
        outputs = torch.cat(chunk_outputs, dim=1)

    loss = outputs.square().sum() + state.square().sum()
    gradients = torch.autograd.grad(
        loss,
        (inputs, module.decay_logit),
    )
    return outputs, state, gradients


def test_forward_matches_explicit_recurrence() -> None:
    """The full-sequence path must match direct state updates."""
    module = ConstantDecayFilter(hidden_size=2, initial_decay=0.25)
    inputs = torch.tensor([[[1.0, 2.0], [3.0, 4.0], [-1.0, 2.0]]])
    initial_state = torch.tensor([[0.5, -0.5]])
    outputs, final_state = module(inputs, initial_state)

    state = initial_state
    expected = []
    for token in inputs.unbind(dim=1):
        state = module.decay.detach() * state + token
        expected.append(state)

    torch.testing.assert_close(outputs, torch.stack(expected, dim=1))
    torch.testing.assert_close(final_state, state)


def test_rescaled_recurrence_matches_exponential_smoothing() -> None:
    """Per-channel rescaling gives the simple exponential smoother."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.65).double()
    inputs = torch.randn(2, 6, 3, dtype=torch.double)
    initial_state = torch.randn(2, 3, dtype=torch.double)
    outputs, final_state = module(inputs, initial_state)
    decay = module.decay.detach()
    smoothing_rate = 1.0 - decay
    smoothed_state = smoothing_rate * initial_state
    smoothed_outputs = []

    for token in inputs.unbind(dim=1):
        smoothed_state = smoothing_rate * token + decay * smoothed_state
        smoothed_outputs.append(smoothed_state)

    torch.testing.assert_close(
        smoothing_rate * outputs,
        torch.stack(smoothed_outputs, dim=1),
    )
    torch.testing.assert_close(smoothing_rate * final_state, smoothed_state)


def test_future_inputs_do_not_change_past_outputs() -> None:
    """A perturbation after a position cannot affect its prior outputs."""
    module = ConstantDecayFilter(hidden_size=3)
    inputs = torch.randn(2, 7, 3)
    changed = inputs.clone()
    changed[:, 4:, :] += 10.0

    outputs, _ = module(inputs)
    changed_outputs, _ = module(changed)

    torch.testing.assert_close(outputs[:, :4], changed_outputs[:, :4])


def test_chunked_and_step_execution_match_full_sequence() -> None:
    """Passing state between chunks must preserve the recurrence."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.7)
    inputs = torch.randn(2, 8, 3)
    full_outputs, full_state = module(inputs)

    first_outputs, state = module.forward_chunk(inputs[:, :3])
    second_outputs, state = module.forward_chunk(inputs[:, 3:6], state)
    third_outputs, state = module.forward_chunk(inputs[:, 6:], state)
    chunked_outputs = torch.cat(
        [first_outputs, second_outputs, third_outputs],
        dim=1,
    )

    state = module.init_state(batch_size=inputs.shape[0])
    step_outputs = []
    for token in inputs.unbind(dim=1):
        output, state = module.step(token, state)
        step_outputs.append(output)
    stepped_outputs = torch.stack(step_outputs, dim=1)

    torch.testing.assert_close(chunked_outputs, full_outputs)
    torch.testing.assert_close(state, full_state)
    torch.testing.assert_close(stepped_outputs, full_outputs)


def test_empty_chunk_preserves_state() -> None:
    """An empty chunk returns no outputs and leaves its state unchanged."""
    module = ConstantDecayFilter(hidden_size=2)
    inputs = torch.empty(3, 0, 2)
    initial_state = torch.randn(3, 2)

    outputs, final_state = module(inputs, initial_state)

    assert outputs.shape == (3, 0, 2)
    torch.testing.assert_close(final_state, initial_state)


def test_initial_state_has_requested_shape_device_and_dtype() -> None:
    """The reset state must match the requested batch and floating dtype."""
    module = ConstantDecayFilter(hidden_size=7)

    state = module.init_state(batch_size=4, dtype=torch.double)

    assert state.shape == (4, 7)
    assert state.device == module.decay_logit.device
    assert state.dtype == torch.double
    assert torch.count_nonzero(state) == 0


@pytest.mark.parametrize("batch_size", [0, -1])
def test_initial_state_rejects_nonpositive_batch(batch_size: int) -> None:
    """A reset state cannot represent an empty or negative batch."""
    module = ConstantDecayFilter(hidden_size=2)

    with pytest.raises(ValueError, match="batch_size"):
        module.init_state(batch_size=batch_size)


def test_initial_state_rejects_nonfloating_dtype() -> None:
    """State tensors must use a floating-point dtype."""
    module = ConstantDecayFilter(hidden_size=2)

    with pytest.raises(ValueError, match="floating-point"):
        module.init_state(batch_size=2, dtype=torch.int64)


@pytest.mark.parametrize("hidden_size", [0, -1])
def test_nonpositive_hidden_size_is_rejected(hidden_size: int) -> None:
    """A recurrence must have at least one state channel."""
    with pytest.raises(ValueError, match="hidden_size"):
        ConstantDecayFilter(hidden_size=hidden_size)


def test_batch_items_are_independent_for_arbitrary_width() -> None:
    """Batched execution must equal independent execution per sequence."""
    module = ConstantDecayFilter(hidden_size=7, initial_decay=0.8)
    inputs = torch.randn(4, 5, 7)

    batch_outputs, batch_state = module(inputs)
    separate_outputs = []
    separate_states = []
    for item in inputs:
        outputs, state = module(item.unsqueeze(0))
        separate_outputs.append(outputs)
        separate_states.append(state)

    torch.testing.assert_close(
        batch_outputs,
        torch.cat(separate_outputs, dim=0),
    )
    torch.testing.assert_close(
        batch_state,
        torch.cat(separate_states, dim=0),
    )


def test_reset_state_starts_an_independent_sequence() -> None:
    """A fresh zero state must discard the preceding sequence history."""
    module = ConstantDecayFilter(hidden_size=2, initial_decay=0.6)
    preceding_inputs = torch.ones(2, 4, 2)
    next_inputs = torch.zeros(2, 3, 2)
    _, preceding_state = module(preceding_inputs)

    continued_outputs, _ = module(next_inputs, preceding_state)
    reset_state = module.init_state(batch_size=next_inputs.shape[0])
    reset_outputs, _ = module.forward_chunk(next_inputs, reset_state)
    fresh_outputs, _ = module(next_inputs)

    torch.testing.assert_close(reset_outputs, fresh_outputs)
    assert not torch.allclose(continued_outputs, fresh_outputs)


def test_zero_and_single_token_inputs() -> None:
    """Zero inputs remain zero and one token initializes the state directly."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.9)
    zero_inputs = torch.zeros(2, 5, 3)
    token = torch.randn(2, 1, 3)

    zero_outputs, zero_state = module(zero_inputs)
    token_outputs, token_state = module(token)

    torch.testing.assert_close(zero_outputs, torch.zeros_like(zero_outputs))
    torch.testing.assert_close(zero_state, torch.zeros_like(zero_state))
    torch.testing.assert_close(token_outputs, token)
    torch.testing.assert_close(token_state, token[:, 0])


def test_state_dict_round_trip_preserves_outputs() -> None:
    """Saving and loading parameters must preserve sequence outputs."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.4)
    inputs = torch.randn(2, 6, 3)
    expected_outputs, expected_state = module(inputs)
    checkpoint = io.BytesIO()
    torch.save(module.state_dict(), checkpoint)
    checkpoint.seek(0)

    restored = ConstantDecayFilter(hidden_size=3, initial_decay=0.7)
    restored.load_state_dict(torch.load(checkpoint, map_location="cpu"))
    actual_outputs, actual_state = restored(inputs)

    torch.testing.assert_close(actual_outputs, expected_outputs)
    torch.testing.assert_close(actual_state, expected_state)


def test_invalid_state_shapes_and_dtypes_are_rejected() -> None:
    """The state must match the input batch, width, and floating dtype."""
    module = ConstantDecayFilter(hidden_size=3)
    inputs = torch.randn(2, 4, 3)

    with pytest.raises(ValueError, match="batch size"):
        module(inputs, torch.zeros(1, 3))
    with pytest.raises(ValueError, match="hidden width"):
        module(inputs, torch.zeros(2, 4))
    with pytest.raises(ValueError, match="same dtype"):
        module(inputs, torch.zeros(2, 3, dtype=torch.double))
    with pytest.raises(ValueError, match="floating-point"):
        module(torch.ones(2, 4, 3, dtype=torch.int64))


@pytest.mark.parametrize(
    ("batch_size", "length", "hidden_size", "initial_decay", "dtype"),
    [
        (1, 1, 1, 0.1, torch.float32),
        (3, 5, 2, 0.7, torch.float32),
        (2, 11, 7, 0.9, torch.float64),
        (4, 3, 5, 0.35, torch.float32),
    ],
)
def test_forward_matches_reference_across_dimensions(
    batch_size: int,
    length: int,
    hidden_size: int,
    initial_decay: float,
    dtype: torch.dtype,
) -> None:
    """Different batches, widths, and lengths preserve the same recurrence."""
    module = ConstantDecayFilter(
        hidden_size=hidden_size,
        initial_decay=initial_decay,
    ).to(dtype=dtype)
    inputs = torch.randn(batch_size, length, hidden_size, dtype=dtype)
    initial_state = torch.randn(batch_size, hidden_size, dtype=dtype)
    decay = module.decay.detach()
    expected_states = []
    state = initial_state.clone()
    for token in inputs.unbind(dim=1):
        state = decay * state + token
        expected_states.append(state)

    outputs, final_state = module(inputs, initial_state)

    torch.testing.assert_close(outputs, torch.stack(expected_states, dim=1))
    torch.testing.assert_close(final_state, state)


@pytest.mark.parametrize("split_points", [(1, 2, 5, 8), (3, 6, 8), (7, 8)])
def test_chunk_boundaries_preserve_outputs(
    split_points: tuple[int, ...],
) -> None:
    """Arbitrary chunk boundaries must produce the full-sequence outputs."""
    module = ConstantDecayFilter(hidden_size=4, initial_decay=0.65)
    inputs = torch.randn(2, 8, 4)
    full_outputs, full_state = module(inputs)
    boundaries = (0, *split_points)
    chunk_outputs = []
    state = module.init_state(batch_size=inputs.shape[0])

    for start, end in zip(boundaries[:-1], boundaries[1:]):
        outputs, state = module.forward_chunk(inputs[:, start:end], state)
        chunk_outputs.append(outputs)

    torch.testing.assert_close(
        torch.cat(chunk_outputs, dim=1),
        full_outputs,
    )
    torch.testing.assert_close(state, full_state)


def test_chunked_execution_preserves_nonzero_initial_state() -> None:
    """Chunk boundaries preserve outputs from a caller-provided state."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.72)
    inputs = torch.randn(2, 9, 3)
    initial_state = torch.randn(2, 3)
    full_outputs, full_state = module(inputs, initial_state)
    chunk_outputs = []
    state = initial_state

    for start, end in ((0, 1), (1, 4), (4, 6), (6, 9)):
        outputs, state = module.forward_chunk(inputs[:, start:end], state)
        chunk_outputs.append(outputs)

    torch.testing.assert_close(torch.cat(chunk_outputs, dim=1), full_outputs)
    torch.testing.assert_close(state, full_state)


@pytest.mark.parametrize(
    "dtype",
    [torch.float16, torch.bfloat16, torch.float64],
)
def test_forward_preserves_supported_floating_dtypes(
    dtype: torch.dtype,
) -> None:
    """CPU recurrence outputs keep supported floating-point input dtypes."""
    module = ConstantDecayFilter(hidden_size=3, initial_decay=0.55)
    inputs = torch.randn(2, 4, 3, dtype=dtype)
    state = module.init_state(batch_size=2, dtype=dtype)

    outputs, final_state = module(inputs, state)

    assert outputs.dtype == dtype
    assert final_state.dtype == dtype
    assert torch.isfinite(outputs).all()
    assert torch.isfinite(final_state).all()


def test_noncontiguous_inputs_match_contiguous_inputs() -> None:
    """Strided feature views must preserve sequence semantics."""
    module = ConstantDecayFilter(hidden_size=4)
    source = torch.randn(2, 7, 8)
    noncontiguous = source[..., ::2]
    contiguous = noncontiguous.contiguous()

    assert not noncontiguous.is_contiguous()
    noncontiguous_outputs, noncontiguous_state = module(noncontiguous)
    contiguous_outputs, contiguous_state = module(contiguous)

    torch.testing.assert_close(noncontiguous_outputs, contiguous_outputs)
    torch.testing.assert_close(noncontiguous_state, contiguous_state)


def test_channels_are_independent() -> None:
    """Changing one channel cannot affect any other channel's recurrence."""
    module = ConstantDecayFilter(hidden_size=4)
    inputs = torch.randn(2, 6, 4)
    changed_inputs = inputs.clone()
    changed_inputs[..., 0] += 5.0

    outputs, state = module(inputs)
    changed_outputs, changed_state = module(changed_inputs)

    torch.testing.assert_close(outputs[..., 1:], changed_outputs[..., 1:])
    torch.testing.assert_close(state[:, 1:], changed_state[:, 1:])


def test_long_constant_input_remains_finite() -> None:
    """A stable decay produces the expected finite geometric accumulation."""
    module = ConstantDecayFilter(hidden_size=1, initial_decay=0.99)
    inputs = torch.ones(1, 4096, 1)
    outputs, final_state = module(inputs)
    decay = module.decay.detach()[0]
    expected = (1.0 - decay.pow(inputs.shape[1])) / (1.0 - decay)

    assert torch.isfinite(outputs).all()
    assert torch.isfinite(final_state).all()
    torch.testing.assert_close(
        final_state[0, 0],
        expected,
        rtol=2e-4,
        atol=2e-4,
    )


def test_full_and_chunked_gradients_match() -> None:
    """Chunking preserves gradients for inputs and decay parameters."""
    module = ConstantDecayFilter(hidden_size=2, initial_decay=0.6).double()
    full_inputs = torch.randn(2, 7, 2, dtype=torch.double, requires_grad=True)
    chunk_inputs = full_inputs.detach().clone().requires_grad_(True)
    full_outputs, full_state, full_gradients = _outputs_state_and_gradients(
        module,
        full_inputs,
    )
    chunk_outputs, chunk_state, chunk_gradients = _outputs_state_and_gradients(
        module,
        chunk_inputs,
        ((0, 2), (2, 5), (5, 7)),
    )

    torch.testing.assert_close(chunk_outputs, full_outputs)
    torch.testing.assert_close(chunk_state, full_state)
    for chunk_gradient, full_gradient in zip(
        chunk_gradients,
        full_gradients,
    ):
        torch.testing.assert_close(
            chunk_gradient,
            full_gradient,
            rtol=1e-10,
            atol=1e-10,
        )


def test_inputs_and_initial_state_are_not_modified() -> None:
    """Forward execution must not mutate caller-owned tensors."""
    module = ConstantDecayFilter(hidden_size=3)
    inputs = torch.randn(2, 5, 3)
    initial_state = torch.randn(2, 3)
    original_inputs = inputs.clone()
    original_state = initial_state.clone()

    module(inputs, initial_state)

    torch.testing.assert_close(inputs, original_inputs)
    torch.testing.assert_close(initial_state, original_state)


def test_step_rejects_state_on_another_device() -> None:
    """A state on a different device is rejected before arithmetic."""
    module = ConstantDecayFilter(hidden_size=3)
    inputs = torch.zeros(2, 3)
    state = torch.empty(2, 3, device="meta")

    with pytest.raises(ValueError, match="same device"):
        module.step(inputs, state)


def test_forward_rejects_empty_batch() -> None:
    """The diagnostic requires at least one sequence in a batch."""
    module = ConstantDecayFilter(hidden_size=3)

    with pytest.raises(ValueError, match="batch_size"):
        module(torch.empty(0, 4, 3))


def test_gradcheck_covers_decay_parameters() -> None:
    """Finite-difference checking includes learned decay parameters."""
    module = ConstantDecayFilter(hidden_size=1).double()
    inputs = torch.randn(
        1,
        3,
        1,
        dtype=torch.double,
        requires_grad=True,
    )
    decay_logit = module.decay_logit.detach().clone().requires_grad_(True)

    def apply_filter(
        values: torch.Tensor,
        logit: torch.Tensor,
    ) -> torch.Tensor:
        """Run the module with a differentiable replacement parameter."""
        result = torch.func.functional_call(
            module,
            {"decay_logit": logit},
            (values,),
        )
        return cast(torch.Tensor, result[0])

    assert torch.autograd.gradcheck(
        apply_filter,
        (inputs, decay_logit),
        eps=1e-6,
        atol=1e-5,
    )


def test_autograd_and_gradcheck() -> None:
    """Input and decay gradients must be finite and numerically consistent."""
    module = ConstantDecayFilter(hidden_size=1).double()
    inputs = torch.randn(1, 3, 1, dtype=torch.double, requires_grad=True)

    assert torch.autograd.gradcheck(
        lambda values: module(values)[0],
        (inputs,),
        eps=1e-6,
        atol=1e-5,
    )
    outputs, _ = module(inputs)
    outputs.square().sum().backward()

    assert inputs.grad is not None
    assert module.decay_logit.grad is not None
    assert torch.isfinite(inputs.grad).all()
    assert torch.isfinite(module.decay_logit.grad).all()


@pytest.mark.parametrize("initial_decay", [0.0, 1.0, -0.1, 1.1])
def test_invalid_decay_is_rejected(initial_decay: float) -> None:
    """Invalid shapes and an out-of-range initial decay raise errors."""
    with pytest.raises(ValueError, match="initial_decay"):
        ConstantDecayFilter(hidden_size=2, initial_decay=initial_decay)


def test_invalid_input_rank_is_rejected() -> None:
    """Sequence inputs must include batch, length, and hidden dimensions."""
    module = ConstantDecayFilter(hidden_size=2)
    with pytest.raises(ValueError, match="shape"):
        module(torch.randn(2, 2))
