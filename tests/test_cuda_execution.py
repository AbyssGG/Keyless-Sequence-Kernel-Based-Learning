"""CUDA execution checks for attributed KSKBL prototypes."""

from __future__ import annotations

import copy
from typing import cast

import pytest
import torch
from torch import nn

from experiments.synthetic.recursive_signature3_tensorsketch import (
    CompressedSignature3State,
    RecursiveSignature3TensorSketch,
)
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore
from kskbl.state import KSKBLState, LogSignatureState
from tests.model_helpers import (
    create_classifier,
)

CUDA_REQUIRED = pytest.mark.skipif(
    not torch.cuda.is_available(), reason="CUDA is not available."
)


def _create_core(core_name: str) -> nn.Module:
    """Create one small core for device-parity tests."""
    if core_name == "signature":
        return TruncatedSignatureCore(path_dim=3, depth=3)
    if core_name == "log_signature":
        return LogSignatureCore(path_dim=3)
    if core_name == "selective_tensor_sketch":
        return SelectiveTensorSketchCore(path_dim=3, sketch_dim=16, seed=7)
    if core_name == "recursive_tensor_sketch":
        return RecursiveSignature3TensorSketch(
            path_dim=3, sketch_dim=16, seed=7
        )
    raise ValueError(f"Unknown core: {core_name}")


def _state_tensors(state: object) -> tuple[torch.Tensor, ...]:
    """Return state tensors in a stable order for CPU/GPU comparisons."""
    if isinstance(state, KSKBLState):
        return state.levels
    if isinstance(state, LogSignatureState):
        return state.first_level, state.second_level
    if isinstance(state, CompressedSignature3State):
        return (
            state.level_zero,
            state.level_one,
            state.level_two,
            state.level_three_sketch,
        )
    raise TypeError(f"Unsupported state type: {type(state).__name__}")


def _assert_states_close(
    cuda_state: object,
    cpu_state: object,
) -> None:
    """Compare matching state tensors after moving the CUDA state to CPU."""
    for cuda_tensor, cpu_tensor in zip(
        _state_tensors(cuda_state), _state_tensors(cpu_state)
    ):
        torch.testing.assert_close(
            cuda_tensor.detach().cpu(),
            cpu_tensor.detach().cpu(),
            rtol=2e-4,
            atol=2e-5,
        )


def _assert_chunked_forward_matches(
    core: nn.Module,
    increments: torch.Tensor,
    mask: torch.Tensor,
) -> None:
    """Check full and two-chunk CUDA execution for a feature core."""
    full_features, _ = core(increments, mask=mask)
    first_features, state = core(
        increments[:, :3],
        mask=mask[:, :3],
    )
    second_features, _ = core(
        increments[:, 3:],
        state,
        mask[:, 3:],
    )
    torch.testing.assert_close(
        torch.cat((first_features, second_features), dim=1),
        full_features,
        rtol=2e-4,
        atol=2e-5,
    )


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "core_name",
    [
        "signature",
        "log_signature",
        "selective_tensor_sketch",
        "recursive_tensor_sketch",
    ],
)
def test_core_forward_backward_and_chunking_match_cpu(core_name: str) -> None:
    """Compare CUDA core outputs, states, gradients, and chunks with CPU."""
    torch.manual_seed(41)
    cpu_core = _create_core(core_name)
    cuda_core = copy.deepcopy(cpu_core).cuda()
    cpu_inputs = torch.randn(2, 7, 3, requires_grad=True)
    cuda_inputs = cpu_inputs.detach().cuda().requires_grad_(True)
    mask = torch.tensor(
        [[True, True, True, False, True, True, False], [True] * 7],
        dtype=torch.bool,
    )

    cpu_features, cpu_state = cpu_core(cpu_inputs, mask=mask)
    cuda_features, cuda_state = cuda_core(
        cuda_inputs,
        mask=mask.cuda(),
    )
    cpu_features.square().mean().backward()
    cuda_features.square().mean().backward()
    torch.cuda.synchronize()

    assert cuda_features.device.type == "cuda"
    torch.testing.assert_close(
        cuda_features.cpu(), cpu_features.detach(), rtol=2e-4, atol=2e-5
    )
    _assert_states_close(cuda_state, cpu_state)
    cpu_gradient = cpu_inputs.grad
    cuda_gradient = cuda_inputs.grad
    assert cpu_gradient is not None
    assert cuda_gradient is not None
    torch.testing.assert_close(
        cuda_gradient.cpu(), cpu_gradient, rtol=3e-4, atol=3e-5
    )
    assert torch.isfinite(cuda_gradient).all()
    _assert_chunked_forward_matches(
        cuda_core,
        cuda_inputs.detach(),
        mask.cuda(),
    )


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "core_name",
    [
        "signature",
        "log_signature",
        "selective_tensor_sketch",
        "recursive_tensor_sketch",
    ],
)
@pytest.mark.parametrize("dtype", [torch.float16, torch.bfloat16])
def test_core_mixed_precision_forward_backward_is_finite(
    core_name: str,
    dtype: torch.dtype,
) -> None:
    """Check CUDA core arithmetic and gradients in low precision."""
    core = _create_core(core_name).to(device="cuda", dtype=dtype)
    increments = torch.randn(
        2,
        7,
        3,
        device="cuda",
        dtype=dtype,
        requires_grad=True,
    )

    features, _ = core(increments)
    features.float().square().mean().backward()
    torch.cuda.synchronize()

    assert features.dtype == dtype
    assert torch.isfinite(features).all()
    assert increments.grad is not None
    assert torch.isfinite(increments.grad).all()


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "core_name",
    [
        "signature",
        "log_signature",
        "selective_tensor_sketch",
        "recursive_tensor_sketch",
    ],
)
def test_core_empty_single_zero_and_reinitialized_state(core_name: str) -> None:
    """Check empty, one-token, zero-input, and fresh-state CUDA behavior."""
    core = _create_core(core_name).cuda()
    empty = torch.empty(2, 0, 3, device="cuda")
    empty_features, empty_state = core(empty)
    assert empty_features.shape == (2, 0, core.feature_size)

    stateful_core = cast(
        TruncatedSignatureCore
        | LogSignatureCore
        | SelectiveTensorSketchCore
        | RecursiveSignature3TensorSketch,
        core,
    )
    initial_state = stateful_core.init_state(2, device="cuda")
    zeros = torch.zeros(2, 1, 3, device="cuda")
    single_features, single_state = core(zeros)
    restarted_features, restarted_state = core(zeros, initial_state)
    assert single_features.shape == (2, 1, core.feature_size)
    assert torch.isfinite(single_features).all()
    _assert_states_close(empty_state, initial_state)
    _assert_states_close(single_state, initial_state)
    _assert_states_close(restarted_state, initial_state)
    torch.testing.assert_close(single_features, restarted_features)
    torch.cuda.synchronize()


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "core_name",
    [
        "signature",
        "log_signature",
        "selective_tensor_sketch",
        "recursive_tensor_sketch",
    ],
)
def test_core_bounded_long_sequence_remains_finite(core_name: str) -> None:
    """Check finite features and gradients on a longer bounded path."""
    generator = torch.Generator(device="cpu").manual_seed(97)
    increments = (
        (1e-3 * torch.randn(2, 512, 3, generator=generator))
        .cuda()
        .requires_grad_(True)
    )
    core = _create_core(core_name).cuda()

    features, state = core(increments)
    loss = features.square().mean()
    loss.backward()
    torch.cuda.synchronize()

    assert torch.isfinite(features).all()
    assert all(torch.isfinite(value).all() for value in _state_tensors(state))
    assert increments.grad is not None
    assert torch.isfinite(increments.grad).all()


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "model_name",
    ["signature", "log_signature", "selective_tensor_sketch"],
)
def test_classifier_forward_backward_matches_cpu(model_name: str) -> None:
    """Compare classifier logits and parameter gradients across devices."""
    torch.manual_seed(53)
    cpu_model = create_classifier(model_name)
    cuda_model = copy.deepcopy(cpu_model).cuda()
    token_ids = torch.randint(1, 8, (3, 7), dtype=torch.long)
    token_ids[1, 5:] = 0
    token_ids[2, 4:] = 0
    lengths = torch.tensor([7, 5, 4], dtype=torch.long)

    cpu_logits = cpu_model(token_ids, lengths)
    cuda_logits = cuda_model(token_ids.cuda(), lengths.cuda())
    cpu_logits.square().mean().backward()
    cuda_logits.square().mean().backward()
    torch.cuda.synchronize()

    torch.testing.assert_close(
        cuda_logits.cpu(), cpu_logits.detach(), rtol=2e-4, atol=2e-5
    )
    cpu_parameters = dict(cpu_model.named_parameters())
    cuda_parameters = dict(cuda_model.named_parameters())
    assert cpu_parameters.keys() == cuda_parameters.keys()
    for name, cpu_parameter in cpu_parameters.items():
        cuda_parameter = cuda_parameters[name]
        assert cuda_parameter.grad is not None
        assert torch.isfinite(cuda_parameter.grad).all()
        if cpu_parameter.grad is not None:
            torch.testing.assert_close(
                cuda_parameter.grad.cpu(),
                cpu_parameter.grad,
                rtol=3e-4,
                atol=3e-5,
            )


@CUDA_REQUIRED
@pytest.mark.parametrize(
    "model_name",
    ["signature", "log_signature", "selective_tensor_sketch"],
)
@pytest.mark.parametrize("dtype", [torch.float16, torch.bfloat16])
def test_classifier_cuda_autocast_forward_backward_is_finite(
    model_name: str,
    dtype: torch.dtype,
) -> None:
    """Check mixed-precision classifier execution and parameter gradients."""
    model = create_classifier(model_name).cuda()
    token_ids = torch.randint(1, 8, (3, 7), device="cuda")
    token_ids[1, 5:] = 0
    token_ids[2, 4:] = 0
    lengths = torch.tensor([7, 5, 4], device="cuda")

    with torch.autocast(device_type="cuda", dtype=dtype):
        logits = model(token_ids, lengths)
        loss = logits.float().square().mean()
    loss.backward()
    torch.cuda.synchronize()

    assert logits.device.type == "cuda"
    assert torch.isfinite(logits).all()
    for parameter in model.parameters():
        if parameter.grad is not None:
            assert torch.isfinite(parameter.grad).all()
