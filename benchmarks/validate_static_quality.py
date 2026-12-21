"""Run and record the repository's local static-quality checks."""

from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy
import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    args = parser.parse_args()
    commands = (
        [
            sys.executable,
            "-m",
            "pyink",
            "--check",
            "kskbl",
            "tests",
            "benchmarks",
            "experiments/synthetic",
        ],
        [sys.executable, "-m", "mypy", "kskbl"],
        [sys.executable, "-m", "pylint", "kskbl", "tests"],
        [
            sys.executable,
            "-m",
            "compileall",
            "-q",
            "kskbl",
            "tests",
            "benchmarks",
            "experiments",
        ],
        [sys.executable, "-m", "pip", "check"],
    )
    commit, dirty = git_metadata()
    started = datetime.now(timezone.utc)
    results: list[dict[str, object]] = []
    for command in commands:
        command_started = datetime.now(timezone.utc)
        completed = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        results.append(
            {
                "command": command,
                "exit_code": completed.returncode,
                "duration_seconds": (
                    datetime.now(timezone.utc) - command_started
                ).total_seconds(),
                "stdout": completed.stdout,
                "stderr": completed.stderr,
            }
        )
    finished = datetime.now(timezone.utc)
    source_paths = sorted(
        path
        for directory in (
            Path("kskbl"),
            Path("tests"),
            Path("benchmarks"),
            Path("experiments"),
        )
        for path in directory.rglob("*.py")
    )
    record = {
        "test_id": "STATIC-QUALITY",
        "scope": "format-types-lint-compile-dependency-consistency",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": "PASS"
        if all(result["exit_code"] == 0 for result in results)
        else "FAIL",
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "duration_seconds": (finished - started).total_seconds(),
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "environment": {
            "platform": platform.platform(),
            "python": sys.version,
            "torch": torch.__version__,
            "numpy": numpy.__version__,
            "cuda_available": torch.cuda.is_available(),
            "xpu_available": hasattr(torch, "xpu") and torch.xpu.is_available(),
        },
        "commands": results,
        "source_hashes": source_hashes(source_paths),
    }
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    args.output_prefix.with_suffix(".json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    args.output_prefix.with_suffix(".txt").write_text(
        "\n\n".join(
            f"$ {' '.join(result['command'])}\n"
            f"exit={result['exit_code']}\n"
            f"{result['stdout']}{result['stderr']}"
            for result in results
        )
        + f"\n\nSTATUS={record['status']}\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "test_id": record["test_id"],
                "status": record["status"],
                "git_commit": commit,
                "working_tree_dirty_at_start": dirty,
            },
            indent=2,
        )
    )
    raise SystemExit(record["status"] != "PASS")


if __name__ == "__main__":
    main()
