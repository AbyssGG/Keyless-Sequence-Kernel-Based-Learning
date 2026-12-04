"""Regression checks for documented K0 prior-art subcases."""

import torch

from kskbl.candidates.constant_decay import ConstantDecayFilter


def test_k0_matches_first_order_string_kernel_nn_case() -> None:
    """K0 matches the n=1 identity-map String Kernel NN recurrence."""
    hidden_size = 4
    module = ConstantDecayFilter(hidden_size=hidden_size).double()
    inputs = torch.randn(2, 7, hidden_size, dtype=torch.double)
    initial_state = torch.randn(2, hidden_size, dtype=torch.double)
    outputs, final_state = module(inputs, initial_state)

    identity_map = torch.eye(hidden_size, dtype=torch.double)
    decay = module.decay.detach()
    reference_state = initial_state
    reference_outputs = []
    for token in inputs.unbind(dim=1):
        preactivation = decay * reference_state + token @ identity_map.T
        reference_state = preactivation
        reference_outputs.append(reference_state)

    torch.testing.assert_close(outputs, torch.stack(reference_outputs, dim=1))
    torch.testing.assert_close(final_state, reference_state)


def test_k0_tied_decay_matches_linear_recurrent_kernel_memory_case() -> None:
    """Tied decay and zero recurrent input feedback recover the scalar case."""
    hidden_size = 3
    module = ConstantDecayFilter(hidden_size=hidden_size).double()
    with torch.no_grad():
        module.decay_logit.fill_(torch.logit(torch.tensor(0.72)).item())

    inputs = torch.randn(2, 6, hidden_size, dtype=torch.double)
    initial_state = torch.randn(2, hidden_size, dtype=torch.double)
    outputs, final_state = module(inputs, initial_state)

    input_map = torch.eye(hidden_size, dtype=torch.double)
    recurrent_input_map = torch.zeros(
        hidden_size, hidden_size, dtype=torch.double
    )
    input_weight = torch.tensor(1.0, dtype=torch.double)
    forget_weight = module.decay.detach()[0]
    reference_state = initial_state
    reference_outputs = []
    for token in inputs.unbind(dim=1):
        recurrent_kernel_input = (
            token @ input_map.T + reference_state @ recurrent_input_map.T
        )
        reference_state = (
            input_weight * recurrent_kernel_input
            + forget_weight * reference_state
        )
        reference_outputs.append(reference_state)

    torch.testing.assert_close(outputs, torch.stack(reference_outputs, dim=1))
    torch.testing.assert_close(final_state, reference_state)
