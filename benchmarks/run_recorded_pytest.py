"""Run the full pytest suite and save its raw output plus run metadata."""

from __future__ import annotations

import argparse
import json
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes


def _hardware() -> dict[str, object]:
    result: dict[str, object] = {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "logical_cpu_count": __import__("os").cpu_count(),
        "system_memory_bytes": None,
        "python": sys.version,
        "torch": torch.__version__,
        "numpy": numpy.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_runtime": torch.version.cuda,
        "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
    }
    try:
        import psutil

        result["system_memory_bytes"] = psutil.virtual_memory().total
        result["psutil"] = psutil.__version__
    except ImportError:
        pass
    if torch.cuda.is_available():
        props = torch.cuda.get_device_properties(0)
        result["cuda_device"] = props.name
        result["cuda_memory_bytes"] = props.total_memory
    if hasattr(torch, "xpu") and torch.xpu.is_available():
        props = torch.xpu.get_device_properties(0)
        result["xpu_device"] = props.name
        result["xpu_memory_bytes"] = getattr(props, "total_memory", None)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--scope", default="full-suite")
    parser.add_argument(
        "--test-path",
        action="append",
        default=[],
        help="Optional pytest path filter.",
    )
    args = parser.parse_args()
    command = [sys.executable, "-m", "pytest", "-q", *args.test_path]
    started = datetime.now(timezone.utc)
    commit, dirty = git_metadata()
    result = subprocess.run(
        command,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    finished = datetime.now(timezone.utc)
    raw_path = args.output_prefix.with_suffix(".txt")
    json_path = args.output_prefix.with_suffix(".json")
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path.write_text(result.stdout, encoding="utf-8")
    summary = next(
        (
            line.strip()
            for line in reversed(result.stdout.splitlines())
            if re.search(r"\b\d+ passed\b", line)
            or re.search(r"\b\d+ failed\b", line)
        ),
        "No pytest summary line found.",
    )
    record = {
        "test_id": "FULL-PYTEST",
        "scope": args.scope,
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": "PASS" if result.returncode == 0 else "FAIL",
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "duration_seconds": (finished - started).total_seconds(),
        "command": command,
        "exit_code": result.returncode,
        "summary": summary,
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "source_hashes": source_hashes(
            sorted(
                path
                for directory in (
                    Path("kskbl"),
                    Path("experiments"),
                    Path("tests"),
                    Path("benchmarks"),
                )
                for path in directory.rglob("*.py")
            )
        ),
        "hardware_software": _hardware(),
        "seed_policy": "Test modules use explicit fixed seeds where declared; no process-wide seed was imposed.",
        "configuration": {
            "pytest_args": command[3:],
            "working_directory": str(Path.cwd()),
        },
        "raw_output": str(raw_path),
    }
    json_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
