"""Build distributions, inspect contents, install the wheel, and smoke-test it."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import torch

from experiments.synthetic.run_artifacts import git_metadata, source_hashes


def _run(
    command: list[str], *, cwd: Path, env: dict[str, str]
) -> dict[str, object]:
    completed = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return {
        "command": command,
        "exit_code": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


def _digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _archive_names(wheel: Path, sdist: Path) -> tuple[list[str], list[str]]:
    with zipfile.ZipFile(wheel) as archive:
        wheel_names = archive.namelist()
    with tarfile.open(sdist, "r:gz") as archive:
        sdist_names = archive.getnames()
    return wheel_names, sdist_names


def _forbidden_names(names: list[str]) -> list[str]:
    forbidden = ("AGENTS.md", ".env", "id_rsa", ".pem", ".key")
    return [
        name
        for name in names
        if any(
            part.lower().endswith(pattern.lower())
            for part in name.split("/")
            for pattern in forbidden
        )
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    build_root = root / "build"
    build_root.mkdir(exist_ok=True)
    output_dir = (
        build_root / f"package-check-{datetime.now(timezone.utc):%Y%m%dT%H%M%S}"
    )
    output_dir.mkdir()
    started = datetime.now(timezone.utc)
    commit, dirty = git_metadata()
    env = os.environ.copy()
    commands: list[dict[str, object]] = []
    status = "PASS"
    error_message = ""

    try:
        commands.append(
            _run(
                [
                    sys.executable,
                    "-m",
                    "build",
                    "--sdist",
                    "--wheel",
                    "--outdir",
                    str(output_dir),
                ],
                cwd=root,
                env=env,
            )
        )
        if commands[-1]["exit_code"] != 0:
            raise RuntimeError("python -m build failed")

        wheels = sorted(output_dir.glob("*.whl"))
        sdists = sorted(output_dir.glob("*.tar.gz"))
        if len(wheels) != 1 or len(sdists) != 1:
            raise RuntimeError("expected one wheel and one source archive")
        wheel, sdist = wheels[0], sdists[0]
        wheel_names, sdist_names = _archive_names(wheel, sdist)
        if not any(name.startswith("kskbl/") for name in wheel_names):
            raise RuntimeError("wheel does not contain the kskbl package")
        forbidden = _forbidden_names(wheel_names + sdist_names)
        if forbidden:
            raise RuntimeError(
                f"archive contains sensitive-name candidates: {forbidden}"
            )

        with tempfile.TemporaryDirectory(
            prefix="kskbl-wheel-smoke-", dir=build_root
        ) as temporary:
            smoke_root = Path(temporary)
            target = smoke_root / "installed"
            install = _run(
                [
                    sys.executable,
                    "-m",
                    "pip",
                    "install",
                    "--no-deps",
                    "--target",
                    str(target),
                    str(wheel),
                ],
                cwd=smoke_root,
                env=env,
            )
            commands.append(install)
            if install["exit_code"] != 0:
                raise RuntimeError(
                    "wheel installation into a clean target failed"
                )
            smoke_env = env.copy()
            smoke_env["PYTHONPATH"] = str(target)
            smoke_code = (
                "import torch; "
                "import sys; "
                "import kskbl; "
                "from pathlib import Path; "
                "from kskbl import KSKBLConfig, KSKBLSequenceClassifier; "
                "model=KSKBLSequenceClassifier(KSKBLConfig(16,8,2,3,padding_idx=0)); "
                "tokens=torch.tensor([[1,2,3,0],[4,5,0,0]]); "
                "lengths=torch.tensor([3,2]); logits=model(tokens,lengths); "
                "logits.square().mean().backward(); "
                "assert logits.shape==(2,3) and torch.isfinite(logits).all(); "
                "assert next(model.parameters()).grad is not None; "
                "assert Path(kskbl.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve()); "
                "print({'logits_shape':list(logits.shape),'finite':bool(torch.isfinite(logits).all()),'torch':torch.__version__})"
            )
            smoke = _run(
                [sys.executable, "-c", smoke_code, str(target.resolve())],
                cwd=smoke_root,
                env=smoke_env,
            )
            commands.append(smoke)
            if smoke["exit_code"] != 0:
                raise RuntimeError(
                    "installed-wheel forward/backward smoke failed"
                )
    except (
        Exception
    ) as error:  # The failed build record is written before exit.
        status = "FAIL"
        error_message = f"{type(error).__name__}: {error}"

    finished = datetime.now(timezone.utc)
    artifacts = [
        {
            "path": path.relative_to(root).as_posix(),
            "size_bytes": path.stat().st_size,
            "sha256": _digest(path),
        }
        for path in sorted(output_dir.iterdir())
        if path.is_file()
    ]
    record = {
        "test_id": "PACKAGE-BUILD",
        "scope": "sdist-wheel-content-and-installed-wheel-smoke",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": status,
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "duration_seconds": (finished - started).total_seconds(),
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "source_hashes": source_hashes(
            (
                Path("pyproject.toml"),
                Path("MANIFEST.in"),
                Path("benchmarks/validate_package_build.py"),
            )
        ),
        "environment": {
            "python": sys.version,
            "torch": torch.__version__,
            "platform": sys.platform,
        },
        "seed": 20261207,
        "commands": commands,
        "artifacts": artifacts,
        "error": error_message,
        "limitations": [
            "Wheel install used --no-deps and the active environment's PyTorch; dependency resolution is checked separately.",
            "This local build record is not a published or signed release artifact.",
        ],
    }
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    args.output_prefix.with_suffix(".json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    args.output_prefix.with_suffix(".txt").write_text(
        "\n\n".join(
            f"$ {' '.join(command['command'])}\n"
            f"exit={command['exit_code']}\n{command['stdout']}{command['stderr']}"
            for command in commands
        )
        + f"\n\nSTATUS={status}\n{error_message}\n",
        encoding="utf-8",
    )
    print(json.dumps(record, indent=2))
    raise SystemExit(status != "PASS")


if __name__ == "__main__":
    main()
