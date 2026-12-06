"""Intel XPU smoke and parity checks for the exact signature baseline."""

from __future__ import annotations

import copy

import pytest
import torch

from kskbl.core import TruncatedSignatureCore

XPU_AVAILABLE = hasattr(torch, "xpu") and torch.xpu.is_available()
pytestmark = pytest.mark.skipif(
    not XPU_AVAILABLE,
    reason="Intel XPU is not available in this PyTorch environment.",
)


def test_signature_core_xpu_matches_cpu_and_streaming() -> None:
    """Check core output, state, gradient, and chunk parity on XPU."""
    torch.manual_seed(73)
    cpu_core = TruncatedSignatureCore(path_dim=3, depth=3)
    xpu_core = copy.deepcopy(cpu_core).to("xpu")
    cpu_inputs = torch.randn(1, 3, 3, requires_grad=True)
    xpu_inputs = cpu_inputs.detach().to("xpu").requires_grad_(True)

    cpu_features, cpu_state = cpu_core(cpu_inputs)
    xpu_features, xpu_state = xpu_core(xpu_inputs)
    cpu_features.square().mean().backward()
    xpu_features.square().mean().backward()
    torch.xpu.synchronize()

    torch.testing.assert_close(
        xpu_features.cpu(), cpu_features.detach(), rtol=3e-4, atol=3e-5
    )
    for xpu_level, cpu_level in zip(
        xpu_state.levels,
        cpu_state.levels,
        strict=True,
    ):
        torch.testing.assert_close(
            xpu_level.cpu(), cpu_level.detach(), rtol=3e-4, atol=3e-5
        )
    assert cpu_inputs.grad is not None
    assert xpu_inputs.grad is not None
    torch.testing.assert_close(
        xpu_inputs.grad.cpu(), cpu_inputs.grad, rtol=4e-4, atol=4e-5
    )
    assert torch.isfinite(xpu_inputs.grad).all()

    first, state = xpu_core.forward_chunk(
        xpu_inputs.detach()[:, :1],
        xpu_core.init_state(1, device="xpu"),
    )
    second, _ = xpu_core.forward_chunk(xpu_inputs.detach()[:, 1:], state)
    torch.testing.assert_close(
        torch.cat((first, second), dim=1),
        xpu_features.detach(),
        rtol=3e-4,
        atol=3e-5,
    )
