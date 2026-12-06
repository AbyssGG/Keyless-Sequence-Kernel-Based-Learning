"""Check local Markdown links, indexed tests, policies, and gap statuses."""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
ALLOWED_STATUSES = {"PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"}
POLICIES = (
    "SECURITY.md",
    "GOVERNANCE.md",
    "CODE_OF_CONDUCT.md",
    "AUTHORS.md",
    "CONTRIBUTING.md",
    "THIRD_PARTY_NOTICES.md",
    "RELEASE_POLICY.md",
)


def _markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if not any(
            part in {".git", ".venv", "build", "dist", "__pycache__"}
            for part in path.relative_to(ROOT).parts
        )
    )


def _target_path(source: Path, destination: str) -> Path | None:
    destination = destination.strip().split()[0].strip("<>")
    parsed = urlsplit(destination)
    if parsed.scheme or destination.startswith("#"):
        return None
    target = unquote(parsed.path)
    if not target:
        return None
    return (source.parent / target).resolve()


def main() -> None:
    errors: list[str] = []
    files = _markdown_files()
    link_count = 0
    for source in files:
        content = source.read_text(encoding="utf-8")
        for match in LINK.finditer(content):
            target = _target_path(source, match.group(1))
            if target is None:
                continue
            link_count += 1
            if not target.exists():
                errors.append(
                    f"{source.relative_to(ROOT)}: broken local link "
                    f"{match.group(1)}"
                )

    index = (ROOT / "docs" / "TEST_DATA_INDEX.md").read_text(encoding="utf-8")
    indexed_modules = set(
        re.findall(r"\]\((?:\.\./)?tests/(test_[^)]+\.py)\)", index)
    )
    actual_modules = {path.name for path in (ROOT / "tests").glob("test_*.py")}
    missing_modules = sorted(actual_modules - indexed_modules)
    if missing_modules:
        errors.append(f"test index omits modules: {', '.join(missing_modules)}")

    with (ROOT / "research" / "TEST_GAP_REGISTER.csv").open(
        encoding="utf-8-sig", newline=""
    ) as source:
        rows = list(csv.DictReader(source))
    counts = Counter(row["status"] for row in rows)
    invalid = [
        row["id"] for row in rows if row["status"] not in ALLOWED_STATUSES
    ]
    if len(rows) != 54:
        errors.append(f"expected 54 registered test groups, found {len(rows)}")
    if invalid:
        errors.append(f"invalid statuses for: {', '.join(invalid)}")
    for policy in POLICIES:
        if not (ROOT / policy).is_file():
            errors.append(f"required policy is missing: {policy}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print(
        f"Documentation checks passed: {len(files)} Markdown files, "
        f"{link_count} local links, {len(actual_modules)} test modules, "
        f"{len(rows)} gap groups ({dict(sorted(counts.items()))})."
    )


if __name__ == "__main__":
    main()
