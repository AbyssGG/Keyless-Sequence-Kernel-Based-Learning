"""Train a tiny diagnostic recurrence on a synthetic lag-one task."""

from __future__ import annotations

import ctypes
import json
import platform
import subprocess
import time
from datetime import datetime
from pathlib import Path
from typing import cast

import torch
from torch import nn

from kskbl.candidates.constant_decay import ConstantDecayFilter


def _cpu_model() -> str:
    """Return the processor name when the operating system exposes it."""
    if platform.system() == "Windows":
        import winreg  # pylint: disable=import-outside-toplevel

        try:
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as registry_key:
                value, _ = winreg.QueryValueEx(
                    registry_key,
                    "ProcessorNameString",
                )
        except OSError:
            return platform.processor() or platform.machine()
        if isinstance(value, str):
            return value.strip()
    return platform.processor() or platform.machine()


def _system_memory_bytes() -> int | None:
    """Return installed physical memory when the operating system exposes it."""
    if platform.system() != "Windows":
        return None

    class MemoryStatus(
        ctypes.Structure
    ):  # pylint: disable=too-few-public-methods
        """Windows memory-status structure used by GlobalMemoryStatusEx."""

        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    memory_status = MemoryStatus()
    # Windows API field names are fixed by the native structure definition.
    memory_status.dwLength = ctypes.sizeof(MemoryStatus)  # pylint: disable=invalid-name,attribute-defined-outside-init
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    query_memory = kernel32.GlobalMemoryStatusEx
    query_memory.argtypes = [ctypes.POINTER(MemoryStatus)]
    query_memory.restype = ctypes.c_bool
    if query_memory(ctypes.byref(memory_status)):
        return int(memory_status.ullTotalPhys)
    return None


def _evaluate_probe(
    model: LagOneProbe,
    inputs: torch.Tensor,
    targets: torch.Tensor,
) -> tuple[float, float]:
    """Return model and zero-predictor mean squared errors."""
    with torch.no_grad():
        predictions = model(inputs)
        model_mse = float(nn.functional.mse_loss(predictions, targets).item())
        zero_mse = float(
            nn.functional.mse_loss(
                torch.zeros_like(targets),
                targets,
            ).item()
        )
    return model_mse, zero_mse


def _train_probe(
    inputs: torch.Tensor,
    targets: torch.Tensor,
) -> tuple[LagOneProbe, float]:
    """Train the probe and return it with elapsed training time."""
    model = LagOneProbe()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.03)
    start_time = time.perf_counter()

    for _ in range(160):
        optimizer.zero_grad(set_to_none=True)
        predictions = model(inputs)
        loss = nn.functional.mse_loss(predictions, targets)
        loss.backward()
        optimizer.step()

    return model, time.perf_counter() - start_time


def _git_commit(repository_root: Path) -> str | None:
    """Return the current commit ID, or None outside a Git checkout."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            check=False,
            cwd=repository_root,
            text=True,
        )
    except OSError:
        return None
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


class LagOneProbe(nn.Module):
    """Predict the preceding scalar input using a decaying state.

    The probe is a sanity check for gradient flow and state use. It is not a
    sequence-model benchmark or an accepted KSKBL architecture.
    """

    def __init__(self) -> None:
        super().__init__()
        self.filter = ConstantDecayFilter(
            hidden_size=1,
            initial_decay=0.7,
        )
        self.readout = nn.Linear(1, 1)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        """Predict x_(t-1) at each position t.

        Args:
            inputs: Random sequence with shape [batch, length, 1].

        Returns:
            Predictions with shape [batch, length, 1].
        """
        states, _ = self.filter(inputs)
        previous_states = torch.cat(
            [torch.zeros_like(states[:, :1]), states[:, :-1]],
            dim=1,
        )
        return cast(torch.Tensor, self.readout(previous_states))


def _lag_one_targets(inputs: torch.Tensor) -> torch.Tensor:
    """Return inputs shifted right by one position."""
    return cast(
        torch.Tensor,
        torch.cat(
            [torch.zeros_like(inputs[:, :1]), inputs[:, :-1]],
            dim=1,
        ),
    )


def run_experiment() -> dict[str, object]:
    """Train the probe and return losses with environment metadata."""
    seed = 20261204
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    generator = torch.Generator(device="cpu").manual_seed(seed)
    train_inputs = torch.randn(128, 64, 1, generator=generator)
    test_inputs = torch.randn(
        32,
        64,
        1,
        generator=torch.Generator(device="cpu").manual_seed(seed + 1),
    )
    train_targets = _lag_one_targets(train_inputs)
    test_targets = _lag_one_targets(test_inputs)

    model, training_seconds = _train_probe(train_inputs, train_targets)
    test_mse, zero_predictor_mse = _evaluate_probe(
        model,
        test_inputs,
        test_targets,
    )

    return {
        "candidate": "K0 constant-decay diagnostic",
        "task": (
            "predict the previous scalar in an independent Gaussian " "sequence"
        ),
        "seed": seed,
        "train_shape": list(train_inputs.shape),
        "test_shape": list(test_inputs.shape),
        "optimizer": "Adam",
        "learning_rate": 0.03,
        "steps": 160,
        "repetitions": 1,
        "parameters": sum(
            parameter.numel() for parameter in model.parameters()
        ),
        "hidden_size": 1,
        "state_size": 1,
        "dtype": str(train_inputs.dtype),
        "compile_mode": "eager",
        "learned_decay": model.filter.decay.detach().cpu().tolist(),
        "test_mse": test_mse,
        "zero_predictor_test_mse": zero_predictor_mse,
        "training_seconds": training_seconds,
        "test_timestamp": datetime.now()
        .astimezone()
        .isoformat(timespec="seconds"),
        "git_commit": _git_commit(Path(__file__).resolve().parents[2]),
        "python": platform.python_version(),
        "pytorch": torch.__version__,
        "operating_system": platform.platform(),
        "cpu": _cpu_model(),
        "system_memory_bytes": _system_memory_bytes(),
        "device": "cpu",
        "torch_threads": torch.get_num_threads(),
        "cuda_available": torch.cuda.is_available(),
        "xpu_available": (hasattr(torch, "xpu") and torch.xpu.is_available()),
        "accelerator_driver_version": None,
        "claim_boundary": (
            "Synthetic sanity check only; no architectural advantage "
            "is claimed."
        ),
    }


def main() -> None:
    """Run the probe and save raw result metadata as JSON."""
    result = run_experiment()
    repository_root = Path(__file__).resolve().parents[2]
    output_path = repository_root / "results" / "lag_one_cpu.json"
    output_path.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
