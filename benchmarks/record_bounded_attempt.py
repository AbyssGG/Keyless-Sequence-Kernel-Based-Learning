"""Record a bounded attempt that did not finish before its timeout."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gap", required=True)
    parser.add_argument("--attempt", required=True)
    parser.add_argument("--device", required=True)
    parser.add_argument("--timeout-seconds", required=True, type=float)
    parser.add_argument("--command", required=True)
    parser.add_argument("--reason", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--sources", nargs="*", type=Path, default=())
    args = parser.parse_args()

    device = torch.device(args.device)
    environment: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "python": sys.version,
        "torch": torch.__version__,
        "numpy": numpy.__version__,
        "device": args.device,
        "cuda_available": torch.cuda.is_available(),
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    if device.type == "cuda" and torch.cuda.is_available():
        props = torch.cuda.get_device_properties(device)
        environment["device_name"] = props.name
        environment["device_memory_bytes"] = props.total_memory
    if device.type == "xpu" and torch.xpu.is_available():
        props = torch.xpu.get_device_properties(device)
        environment["device_name"] = props.name
        environment["device_memory_bytes"] = getattr(
            props, "total_memory", None
        )

    record = {
        "gap_id": args.gap,
        "attempt": args.attempt,
        "status": "BLOCKED",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "command": args.command,
        "timeout_seconds": args.timeout_seconds,
        "git": git_metadata(),
        "environment": environment,
        "reason": args.reason,
        "stdout_artifact": str(args.output.with_suffix(".stdout.txt")),
        "source_hashes": source_hashes(args.sources),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    args.output.with_suffix(".stdout.txt").touch(exist_ok=True)
    print(
        json.dumps(
            {"gap_id": args.gap, "attempt": args.attempt, "status": "BLOCKED"}
        )
    )


if __name__ == "__main__":
    main()
