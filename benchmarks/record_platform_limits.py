"""Record unavailable platform and energy-meter scopes without fake runs."""

from __future__ import annotations

import argparse
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes

TESTS = {
    "TG-H07": (
        "rocm",
        "No AMD ROCm device/runtime is visible to the current Windows PyTorch environment.",
    ),
    "TG-H08": (
        "mps",
        "Apple MPS requires an Apple/macOS environment; the current host is Windows.",
    ),
    "TG-H09": (
        "linux",
        "The current host is Windows; no Linux kernel/distribution environment is available.",
    ),
    "TG-H10": (
        "macos",
        "The current host is Windows; no macOS hardware/runtime is available.",
    ),
    "TG-H11": (
        "intel_discrete_gpu",
        "The visible Intel XPU reports Intel(R) Graphics integrated device; no Intel Arc discrete GPU is visible.",
    ),
    "TG-H12": (
        "second_nvidia",
        "Only one NVIDIA device is visible in the local device inventory.",
    ),
    "TG-P03": (
        "energy",
        "No calibrated wall-power/energy meter is configured. GPU instantaneous telemetry cannot meet the registered calibration, idle-baseline, and uncertainty requirements.",
    ),
    "TG-P05": (
        "baselines/mamba",
        "The official Mamba package lists Linux as a core requirement; the available host is Windows and no Linux baseline environment is configured.",
    ),
    "TG-P06": (
        "baselines/mamba2",
        "The official Mamba repository/package requires Linux for its supported core environment; the available host is Windows and no Linux baseline environment is configured.",
    ),
    "TG-D03": (
        "intel_npu",
        "No Intel NPU device or compatible runtime is enumerated or configured on the available host.",
    ),
}


def _command(command: list[str]) -> dict[str, object]:
    try:
        completed = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
        return {
            "command": command,
            "exit_code": completed.returncode,
            "stdout": completed.stdout.strip(),
            "stderr": completed.stderr.strip(),
        }
    except (OSError, subprocess.TimeoutExpired) as error:
        return {
            "command": command,
            "exception_type": type(error).__name__,
            "exception_message": str(error),
        }


def _inventory() -> dict[str, object]:
    inventory: dict[str, object] = {
        "platform": platform.platform(),
        "system": platform.system(),
        "release": platform.release(),
        "processor": platform.processor(),
        "python": sys.version,
        "torch": torch.__version__,
        "numpy": numpy.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_runtime": torch.version.cuda,
        "rocm_runtime": torch.version.hip,
        "mps_available": bool(
            hasattr(torch.backends, "mps") and torch.backends.mps.is_available()
        ),
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    if torch.cuda.is_available():
        inventory["nvidia_devices"] = [
            {
                "name": torch.cuda.get_device_properties(index).name,
                "index": index,
                "total_memory_bytes": torch.cuda.get_device_properties(
                    index
                ).total_memory,
            }
            for index in range(torch.cuda.device_count())
        ]
    if hasattr(torch, "xpu") and torch.xpu.is_available():
        inventory["xpu_devices"] = [
            {
                "name": torch.xpu.get_device_properties(index).name,
                "index": index,
                "total_memory_bytes": getattr(
                    torch.xpu.get_device_properties(index), "total_memory", None
                ),
            }
            for index in range(torch.xpu.device_count())
        ]
    commands = []
    if shutil.which("nvidia-smi"):
        commands.append(_command(["nvidia-smi", "-L"]))
        commands.append(
            _command(
                [
                    "nvidia-smi",
                    "--query-gpu=power.draw,power.limit",
                    "--format=csv,noheader,nounits",
                ]
            )
        )
    if platform.system() == "Windows":
        commands.append(
            _command(
                [
                    "powershell.exe",
                    "-NoProfile",
                    "-Command",
                    "Get-PnpDevice -Class Display | Select-Object -ExpandProperty FriendlyName",
                ]
            )
        )
        commands.append(
            _command(
                [
                    "powershell.exe",
                    "-NoProfile",
                    "-Command",
                    "Get-PnpDevice | Where-Object {$_.FriendlyName -match 'NPU|Neural'} | Select-Object -ExpandProperty FriendlyName",
                ]
            )
        )
    inventory["hardware_inventory_commands"] = commands
    return inventory


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--only", choices=tuple(TESTS))
    args = parser.parse_args()
    inventory = _inventory()
    commit, dirty = git_metadata()
    hashes = source_hashes((Path("benchmarks/record_platform_limits.py"),))
    tests = {args.only: TESTS[args.only]} if args.only else TESTS
    for test_id, (stem, reason) in tests.items():
        record = {
            "test_id": test_id,
            "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
            "status": "BLOCKED",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "command": f'"{sys.executable}" -m benchmarks.record_platform_limits --output-dir {args.output_dir}',
            "git_commit": commit,
            "working_tree_dirty": dirty,
            "environment": inventory,
            "reason": reason,
            "next_validation": "Run the registered protocol on the named hardware/runtime and append its software, driver, measurements, and raw logs.",
            "source_hashes": hashes,
        }
        if test_id == "TG-P03":
            record["measurement_status"] = (
                "No calibrated energy measurement performed."
            )
            record["available_non_energy_telemetry"] = (
                "nvidia-smi power.draw, when reported, is instantaneous and was not integrated or calibrated."
            )
        if test_id in ("TG-P05", "TG-P06"):
            record["external_evidence"] = [
                {
                    "title": "Official Mamba installation requirements",
                    "url": "https://github.com/state-spaces/mamba/blob/main/README.md",
                    "observation": "The upstream README lists Linux as a core requirement; no Mamba package was installed or benchmarked on this Windows host.",
                },
                {
                    "title": "Official Mamba project metadata",
                    "url": "https://github.com/state-spaces/mamba/blob/main/pyproject.toml",
                    "observation": "Use the attributed upstream package only after matching its supported Linux/PyTorch/CUDA environment.",
                },
            ]
        output_path = args.output_dir / f"{stem}.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(record, indent=2) + "\n", encoding="utf-8"
        )
        print(f"{test_id}: BLOCKED -> {output_path}")


if __name__ == "__main__":
    main()
