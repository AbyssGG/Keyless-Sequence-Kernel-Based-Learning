"""Create or validate a content-hashed index of recorded test artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT_ROOT = ROOT / "results" / "test_gaps"
MANIFEST = ARTIFACT_ROOT / "ARTIFACT_MANIFEST.csv"
FIELDS = (
    "path",
    "kind",
    "sha256",
    "size_bytes",
    "test_id",
    "scope",
    "status",
    "git_commit",
    "working_tree_dirty",
    "related_json",
)


def _related_json(path: Path) -> Path | None:
    if path.suffix == ".json":
        return path
    if path.name.endswith(".stdout.txt"):
        candidate = path.with_name(path.name[: -len(".stdout.txt")] + ".json")
    else:
        candidate = path.with_suffix(".json")
    return candidate if candidate.is_file() else None


def _metadata(path: Path) -> dict[str, Any]:
    record_path = _related_json(path)
    if record_path is None:
        return {}
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(
            f"Invalid JSON evidence {record_path}: {error}"
        ) from error
    return {
        "test_id": record.get("test_id", ""),
        "scope": record.get("scope", ""),
        "status": record.get("status", ""),
        "git_commit": record.get("git_commit", ""),
        "working_tree_dirty": record.get(
            "working_tree_dirty_at_start", record.get("working_tree_dirty", "")
        ),
        "related_json": record_path.relative_to(ROOT).as_posix(),
    }


def render_manifest() -> str:
    """Render the deterministic index of available test evidence."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    paths = [
        path
        for path in ARTIFACT_ROOT.rglob("*")
        if path.is_file()
        and path != MANIFEST
        and path.suffix.lower() in {".json", ".txt"}
    ]
    paths.sort(key=lambda path: path.relative_to(ROOT).as_posix())
    for path in paths:
        relative_path = path.relative_to(ROOT).as_posix()
        metadata = _metadata(path)
        # Hash the Git-normalized form so Windows CRLF checkouts match CI's LF.
        content = path.read_bytes().replace(b"\r\n", b"\n")
        writer.writerow(
            {
                "path": relative_path,
                "kind": "json"
                if path.suffix.lower() == ".json"
                else "raw_output",
                "sha256": hashlib.sha256(content).hexdigest(),
                "size_bytes": len(content),
                **metadata,
            }
        )
    return output.getvalue()


def main() -> None:
    """Create the evidence index or check it against the current tree."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, default=MANIFEST)
    args = parser.parse_args()
    rendered = render_manifest()
    if args.check:
        try:
            existing = args.output.read_text(encoding="utf-8")
        except OSError as error:
            raise SystemExit(f"Manifest unavailable: {error}") from error
        if existing != rendered:
            existing_lines = existing.splitlines()
            rendered_lines = rendered.splitlines()
            for index in range(max(len(existing_lines), len(rendered_lines))):
                recorded = (
                    existing_lines[index]
                    if index < len(existing_lines)
                    else "<missing>"
                )
                current = (
                    rendered_lines[index]
                    if index < len(rendered_lines)
                    else "<missing>"
                )
                if recorded != current:
                    print(
                        f"First manifest mismatch at line {index + 1}:\n"
                        f"  recorded: {recorded}\n"
                        f"  current:  {current}",
                        file=sys.stderr,
                    )
                    break
            raise SystemExit(
                "Artifact manifest is stale; run python -m "
                "benchmarks.index_test_artifacts to refresh it."
            )
        print(f"Artifact manifest is current: {args.output.relative_to(ROOT)}")
        return
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8", newline="")
    row_count = max(0, rendered.count("\n") - 1)
    print(
        f"Indexed {row_count} test artifacts in {args.output.relative_to(ROOT)}"
    )


if __name__ == "__main__":
    main()
