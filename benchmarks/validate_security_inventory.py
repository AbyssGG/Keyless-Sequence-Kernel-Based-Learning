"""Audit the active Python environment, secret patterns, and a locked SBOM."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes

ROOT = Path(__file__).resolve().parents[1]
BLACK_ACTION_ADVISORY = "CVE-2026-114134"
BLACK_ACTION_VERSION = "26.5.1"
BLACK_ACTION_ADVISORY_URL = "https://github.com/advisories/GHSA-cg8m-r9f2-5wm2"
SECRET_PATTERNS = {
    "private-key-block": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"
    ),
    "aws-access-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "github-token": re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"
    ),
    "slack-token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    "stripe-live-secret": re.compile(r"\bsk_live_[A-Za-z0-9]{24,}\b"),
    "credential-url": re.compile(
        r"\b[a-zA-Z][a-zA-Z0-9+.-]*://[^/@\s]+:[^/@\s]+@"
    ),
    "literal-secret-assignment": re.compile(
        r"(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*=\s*['\"][^'\"\s]{16,}['\"]"
    ),
}


def _run(command: list[str], cwd: Path) -> dict[str, Any]:
    result = subprocess.run(
        command,
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return {
        "command": command,
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }


def _tracked_and_new_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    return sorted(
        ROOT / Path(name.decode("utf-8"))
        for name in result.stdout.split(b"\0")
        if name and (ROOT / Path(name.decode("utf-8"))).is_file()
    )


def _secret_findings(paths: list[Path]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for path in paths:
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            for name, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    findings.append(
                        {
                            "path": path.relative_to(ROOT).as_posix(),
                            "line": line_number,
                            "rule": name,
                        }
                    )
    return findings


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _black_action_is_configured() -> bool:
    workflows = ROOT / ".github" / "workflows"
    if not workflows.is_dir():
        return False
    return any(
        re.search(
            r"(?m)^\s*uses:\s*psf/black@",
            path.read_text(encoding="utf-8"),
        )
        for path in workflows.rglob("*.yml")
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument(
        "--sbom",
        type=Path,
        default=Path("research/sbom/kskbl-python314-cpu-dev-test.cdx.json"),
    )
    args = parser.parse_args()
    started = datetime.now(timezone.utc)
    commit, dirty = git_metadata()
    paths = _tracked_and_new_files()
    secret_findings = _secret_findings(paths)
    audit = _run(
        [
            sys.executable,
            "-m",
            "pip_audit",
            "--progress-spinner",
            "off",
            "--format",
            "json",
        ],
        ROOT,
    )
    args.sbom.parent.mkdir(parents=True, exist_ok=True)
    sbom_command = _run(
        [
            sys.executable,
            "-m",
            "cyclonedx_py",
            "environment",
            "--pyproject",
            "pyproject.toml",
            str(sys.executable),
            "--output-reproducible",
            "--output-file",
            str(args.sbom),
        ],
        ROOT,
    )
    sbom_exists = args.sbom.is_file() and sbom_command["exit_code"] == 0
    sbom_data: dict[str, Any] = {}
    if sbom_exists:
        try:
            sbom_data = json.loads(args.sbom.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            sbom_exists = False
    components = sbom_data.get("components", [])
    missing_license = sorted(
        component.get("name", "unknown")
        for component in components
        if not component.get("licenses")
    )
    try:
        audit_data = json.loads(str(audit["stdout"]) or "{}")
    except json.JSONDecodeError:
        audit_data = {}
    vulnerabilities = [
        {
            "name": dependency.get("name"),
            "version": dependency.get("version"),
            "id": vulnerability.get("id"),
            "fix_versions": vulnerability.get("fix_versions", []),
        }
        for dependency in audit_data.get("dependencies", [])
        for vulnerability in dependency.get("vulns", [])
    ]
    black_action_used = _black_action_is_configured()
    contextual_exceptions = [
        vulnerability
        for vulnerability in vulnerabilities
        if vulnerability["name"].lower() == "black"
        and vulnerability["version"] == BLACK_ACTION_VERSION
        and vulnerability["id"] == BLACK_ACTION_ADVISORY
        and not black_action_used
    ]
    unresolved_vulnerabilities = [
        vulnerability
        for vulnerability in vulnerabilities
        if vulnerability not in contextual_exceptions
    ]
    audit_parsed = bool(audit_data) or not str(audit["stdout"]).strip()
    audit_clear = audit["exit_code"] == 0 or (
        audit_parsed and vulnerabilities and not unresolved_vulnerabilities
    )
    status = (
        "PASS"
        if audit_clear
        and sbom_exists
        and not secret_findings
        and not unresolved_vulnerabilities
        else "FAIL"
    )
    finished = datetime.now(timezone.utc)
    record = {
        "test_id": "SECURITY-INVENTORY",
        "scope": "active-python-environment-current-tree-secret-patterns-and-cpu-test-environment-sbom",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": status,
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "duration_seconds": (finished - started).total_seconds(),
        "command": [
            sys.executable,
            "-m",
            "benchmarks.validate_security_inventory",
        ],
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "environment": {
            "platform": platform.platform(),
            "python": sys.version,
            "torch": torch.__version__,
            "audited_file_count": len(paths),
        },
        "source_hashes": source_hashes(
            (
                Path("pyproject.toml"),
                Path("requirements-cpu.lock"),
                Path("benchmarks/validate_security_inventory.py"),
            )
        ),
        "dependency_audit": {
            "command": audit["command"],
            "exit_code": audit["exit_code"],
            "vulnerabilities": vulnerabilities,
            "contextual_exceptions": contextual_exceptions,
            "unresolved_vulnerabilities": unresolved_vulnerabilities,
            "black_github_action_configured": black_action_used,
            "context": (
                "CVE-2026-114134 affects Black's bundled GitHub Action when "
                "use_pyproject=true; this repository invokes Pyink and does "
                "not configure psf/black as an Action. The finding remains "
                "visible and is reclassified only for the exact package, "
                "version, advisory, and workflow condition. See the linked "
                "GitHub advisory."
            ),
        },
        "secret_scan": {
            "method": "Targeted high-confidence patterns on git-tracked and non-ignored new files; findings expose path/line/rule only.",
            "patterns": sorted(SECRET_PATTERNS),
            "findings": secret_findings,
            "scope_limit": "Does not scan unreachable or historical Git objects and is not a general DLP scanner.",
        },
        "sbom": {
            "command": sbom_command["command"],
            "exit_code": sbom_command["exit_code"],
            "path": args.sbom.as_posix(),
            "sha256": _sha256(args.sbom) if sbom_exists else None,
            "component_count": len(components),
            "components_without_declared_license": missing_license,
            "spec_version": sbom_data.get("specVersion"),
        },
        "notes": [
            "The SBOM describes the active Python 3.14 CPU development/test environment plus the KSKBL root component; it is not an SBOM for an unpublished release artifact.",
            "License metadata gaps, if any, require review against upstream package notices before binary redistribution.",
        ],
    }
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    args.output_prefix.with_suffix(".json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    raw_lines = [
        "DEPENDENCY AUDIT",
        str(audit["command"]),
        f"exit={audit['exit_code']}",
        str(audit["stdout"]),
        str(audit["stderr"]),
        "SBOM GENERATION",
        str(sbom_command["command"]),
        f"exit={sbom_command['exit_code']}",
        str(sbom_command["stdout"]),
        str(sbom_command["stderr"]),
        "SECRET FINDINGS (path/line/rule only)",
        json.dumps(secret_findings, indent=2),
        f"STATUS={status}",
    ]
    args.output_prefix.with_suffix(".txt").write_text(
        "\n".join(raw_lines) + "\n", encoding="utf-8"
    )
    print(json.dumps(record, indent=2))
    raise SystemExit(status != "PASS")


if __name__ == "__main__":
    main()
