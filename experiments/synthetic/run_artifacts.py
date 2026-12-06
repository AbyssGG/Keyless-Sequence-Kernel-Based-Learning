"""Shared helpers for reproducible synthetic experiment records."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Sequence


def source_hashes(source_paths: Sequence[Path]) -> dict[str, str]:
    """Return SHA-256 hashes for paths relative to the repository root."""
    root = Path(__file__).resolve().parents[2]
    return {
        str(path): hashlib.sha256((root / path).read_bytes()).hexdigest()
        for path in source_paths
    }


def git_metadata() -> tuple[str | None, bool]:
    """Return the checked-out revision and working-tree status."""
    revision = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        check=False,
        capture_output=True,
        text=True,
    )
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        check=False,
        capture_output=True,
        text=True,
    )
    return (
        revision.stdout.strip() if revision.returncode == 0 else None,
        bool(status.stdout.strip()),
    )


def write_json(path: Path, result: dict[str, object]) -> None:
    """Write a JSON experiment record with stable indentation."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
