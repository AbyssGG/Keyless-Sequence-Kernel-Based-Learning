"""Audit candidate records, progress events, source seeds, and Git provenance."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from experiments.sweep.run import (
    ROOT,
    RUNS_DIR,
    SWEEP,
    LOG_PATH,
    append_log,
    expand_matrix,
    load_matrix,
    mapping_digest,
    method_support,
    raw_feature_dim,
    read_record,
    seed_values,
    expected_actual_width,
    make_dataset,
    build_core,
)

REQUIRED = (
    "schema_version",
    "run_id",
    "experiment_phase",
    "matrix_sha",
    "pushed_sha",
    "method",
    "order",
    "width",
    "actual_width",
    "raw_feature_dim",
    "binding_count",
    "vocabulary_size",
    "input_dim",
    "sequence_length",
    "seed_id",
    "data_seed",
    "projection_seed",
    "initialization_seed",
    "training_config",
    "dataset_config",
    "train_accuracy",
    "validation_accuracy",
    "test_accuracy",
    "train_sample_count",
    "validation_sample_count",
    "test_sample_count",
    "test_correct_count",
    "chance_accuracy",
    "parameter_count",
    "state_size_bytes",
    "feature_extraction_seconds",
    "training_seconds",
    "evaluation_seconds",
    "runtime_seconds",
    "peak_memory_bytes",
    "device",
    "environment",
    "status",
    "reason",
    "started_at",
    "finished_at",
    "error_details",
)
STATUSES = {"COMPLETED", "SKIPPED", "FAILED", "PENDING"}


def command(args: list[str]) -> str:
    return subprocess.check_output(
        args, cwd=ROOT, text=True, stderr=subprocess.STDOUT
    ).strip()


def read_events() -> tuple[dict[str, str], list[str]]:
    lines = (
        LOG_PATH.read_text(encoding="utf-8-sig").splitlines()
        if LOG_PATH.exists()
        else []
    )
    current: dict[str, str] = {}
    for line in lines:
        if " DUPLICATE_VERIFIED " in line:
            continue
        for event, status in (
            ("COMPLETED", "COMPLETED"),
            ("FAILED", "FAILED"),
            ("PENDING", "PENDING"),
        ):
            if f"] {event} " in line:
                match = re.search(r"\brun_id=([^\s]+)", line)
                if match:
                    current[match.group(1)] = status
                break
        if "] SKIP " in line:
            match = re.search(r"\brun_id=([^\s]+)", line)
            if match and "reason=DUPLICATE_VERIFIED" not in line:
                current[match.group(1)] = "SKIPPED"
    return current, lines


def _reachable(sha: str, remote_sha: str) -> bool:
    try:
        subprocess.check_call(
            ["git", "cat-file", "-e", f"{sha}^{{commit}}"],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        subprocess.check_call(
            ["git", "merge-base", "--is-ancestor", sha, remote_sha],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return True
    except subprocess.CalledProcessError:
        return False


def _commit_details(sha: str) -> dict[str, Any]:
    metadata = command(
        ["git", "show", "-s", "--format=%H%x09%an%x09%ae%x09%s", sha]
    ).split("\t", 3)
    name_status = command(
        ["git", "diff-tree", "--no-commit-id", "--name-status", "-r", sha]
    )
    changes = []
    for line in name_status.splitlines():
        state, _, path = line.partition("\t")
        if state and path:
            changes.append({"status": state, "path": path.replace("\\", "/")})
    return {
        "sha": metadata[0] if metadata else sha,
        "author": metadata[1] if len(metadata) > 1 else "unknown",
        "author_email": metadata[2] if len(metadata) > 2 else "unknown",
        "subject": metadata[3] if len(metadata) > 3 else "",
        "changes": changes,
    }


def audit(
    matrix: dict[str, Any] | None = None, matrix_sha: str | None = None
) -> dict[str, Any]:
    """Return a deterministic audit report; never mutate or repair raw runs."""
    if matrix is None or matrix_sha is None:
        matrix, matrix_sha = load_matrix()
    candidates = expand_matrix(matrix)
    expected = {item["run_id"]: item for item in candidates}
    expected_count = int(matrix["plan_counts"]["total"])
    issues: list[str] = []
    records: dict[str, dict[str, Any]] = {}
    duplicate_run_ids = 0
    filenames: dict[str, str] = {}
    if RUNS_DIR.exists():
        for path in sorted(RUNS_DIR.glob("*.json")):
            try:
                record = read_record(path)
            except Exception as exc:
                issues.append(
                    f"invalid JSON {path.name}: {type(exc).__name__}: {exc}"
                )
                continue
            run_id = str(record.get("run_id", ""))
            if run_id in records:
                duplicate_run_ids += 1
                issues.append(f"duplicate current run_id {run_id}")
            else:
                records[run_id] = record
                filenames[run_id] = path.name
    invalid: list[str] = []
    missing: list[str] = []
    # Each data_seed defines the same source split across methods, orders,
    # widths, and phases. Cache the regenerated split hashes to avoid doing
    # identical dataset reconstruction once per run during full audits.
    mapping_hashes_by_seed: dict[int, tuple[str, str]] = {}
    counts = {status: 0 for status in STATUSES}
    for run_id, item in expected.items():
        record = records.get(run_id)
        if record is None:
            missing.append(run_id)
            continue
        before = len(issues)
        filename = f"{run_id}.json"
        if filenames.get(run_id) != filename or record.get("run_id") != run_id:
            issues.append(f"filename/run_id mismatch for {run_id}")
        for field in REQUIRED:
            if field not in record:
                issues.append(f"{run_id} missing field {field}")
        if record.get("status") not in STATUSES:
            issues.append(f"{run_id} invalid status {record.get('status')}")
        else:
            counts[str(record["status"])] += 1
        if record.get("matrix_sha") != matrix_sha:
            issues.append(f"{run_id} matrix_sha mismatch")
        identity_fields = (
            "experiment_phase",
            "method",
            "order",
            "width",
            "binding_count",
            "seed_id",
        )
        for field in identity_fields:
            if record.get(field) != item[field]:
                issues.append(
                    f"{run_id} identity field {field} differs from matrix"
                )
        task = matrix["audited_existing_task"]
        raw = raw_feature_dim(int(task["input_dim"]), int(item["order"]))
        if record.get("raw_feature_dim") != raw:
            issues.append(f"{run_id} raw_feature_dim mismatch")
        skip_code, skip_reason, sketch_width = method_support(item, matrix)
        if skip_code:
            if record.get("status") != "SKIPPED":
                issues.append(
                    f"{run_id} unsupported combination lacks SKIPPED status"
                )
            if record.get("skip_code") != skip_code:
                issues.append(f"{run_id} skip code mismatch")
            if (
                not isinstance(record.get("reason"), str)
                or not record["reason"]
            ):
                issues.append(f"{run_id} skip reason missing")
            if skip_code == "OTHER" and not record["reason"].startswith(
                "OTHER:"
            ):
                issues.append(
                    f"{run_id} OTHER reason lacks a specific explanation"
                )
            if skip_code != "OTHER" and record.get("reason") != skip_code:
                issues.append(f"{run_id} reason code differs from skip_code")
        elif record.get("status") == "SKIPPED":
            if record.get("skip_code") not in {
                "DIM_GT_H",
                "METHOD_UNSUPPORTED",
                "OOM",
                "DUPLICATE_VERIFIED",
            } and not str(record.get("reason", "")).startswith("OTHER:"):
                issues.append(f"{run_id} has an invalid skip reason")
        seeds = seed_values(item, matrix, sketch_width)
        for field, value in seeds.items():
            if record.get(field) != value:
                issues.append(
                    f"{run_id} {field} does not match matrix seed derivation"
                )
        if record.get("status") == "COMPLETED":
            expected_width = expected_actual_width(
                item, int(task["input_dim"]), sketch_width
            )
            if record.get(
                "actual_width"
            ) != expected_width or expected_width != int(item["width"]):
                issues.append(
                    f"{run_id} actual_width does not match method output"
                )
            if not record.get("started_at") or not record.get("finished_at"):
                issues.append(f"{run_id} completion timestamps missing")
            saved_details = record.get("method_details") or {}
            core, projection, details = build_core(
                item, matrix, seeds["projection_seed"], sketch_width
            )
            core_width = int(getattr(core, "feature_size"))
            if item["method"] in {"exact", "gaussian"} and core_width != raw:
                issues.append(
                    f"{run_id} raw core dimension differs from raw_feature_dim"
                )
            if (
                item["method"] in {"ts", "recursive_ts"}
                and core_width != expected_width
            ):
                issues.append(
                    f"{run_id} compressed core output dimension differs from H"
                )
            if item["method"] == "gaussian" and saved_details.get(
                "projection_shape"
            ) != [raw, int(item["width"])]:
                issues.append(
                    f"{run_id} Gaussian projection shape differs from raw dimension and H"
                )
            hash_field = (
                "projection_sha256"
                if item["method"] == "gaussian"
                else "fixed_buffers_sha256"
            )
            if item["method"] != "exact" and details.get(
                hash_field
            ) != saved_details.get(hash_field):
                issues.append(
                    f"{run_id} randomized map hash is not reproducible"
                )
            del core, projection
            for field in ("train_accuracy", "test_accuracy", "chance_accuracy"):
                value = record.get(field)
                if (
                    not isinstance(value, (int, float))
                    or not 0.0 <= float(value) <= 1.0
                ):
                    issues.append(f"{run_id} {field} is not in [0,1]")
            if (
                record.get("validation_accuracy") is not None
                or record.get("validation_sample_count") is not None
            ):
                issues.append(
                    f"{run_id} validation values must remain null per audited source task"
                )
            if "validation_accuracy" not in record.get(
                "missing_metric_reasons", {}
            ):
                issues.append(f"{run_id} missing validation reason")
            train_n = int(task["train_sample_count"])
            test_n = int(task["test_sample_count"])
            if (
                record.get("train_sample_count") != train_n
                or record.get("test_sample_count") != test_n
            ):
                issues.append(f"{run_id} sample counts differ from source task")
            correct = record.get("test_correct_count")
            test_acc = record.get("test_accuracy")
            if not isinstance(correct, int) or not 0 <= correct <= test_n:
                issues.append(f"{run_id} test_correct_count invalid")
            elif abs(float(test_acc) - correct / test_n) > 1e-12:
                issues.append(
                    f"{run_id} test accuracy and correct count disagree"
                )
            if (
                record.get("dataset_config", {}).get(
                    "test_label_access_for_training"
                )
                is not False
            ):
                issues.append(
                    f"{run_id} test-label training isolation not recorded"
                )
            if (
                record.get("training_config", {}).get(
                    "test_data_used_for_training"
                )
                is not False
            ):
                issues.append(
                    f"{run_id} test labels marked as used for training"
                )
            if (
                record.get("dataset_config", {}).get(
                    "train_test_mapping_disjoint"
                )
                is not True
            ):
                issues.append(f"{run_id} train/test mapping isolation failed")
            if record.get("dataset_config", {}).get(
                "train_mapping_hash"
            ) == record.get("dataset_config", {}).get("test_mapping_hash"):
                issues.append(
                    f"{run_id} train/test mapping hashes are identical"
                )
            data_seed = int(record["data_seed"])
            if data_seed not in mapping_hashes_by_seed:
                regenerated_train, regenerated_test = make_dataset(data_seed)
                mapping_hashes_by_seed[data_seed] = (
                    mapping_digest(regenerated_train.mappings),
                    mapping_digest(regenerated_test.mappings),
                )
            regenerated_train_hash, regenerated_test_hash = (
                mapping_hashes_by_seed[data_seed]
            )
            if regenerated_train_hash != record.get("dataset_config", {}).get(
                "train_mapping_hash"
            ):
                issues.append(f"{run_id} train split hash is not reproducible")
            if regenerated_test_hash != record.get("dataset_config", {}).get(
                "test_mapping_hash"
            ):
                issues.append(f"{run_id} test split hash is not reproducible")
            if record.get("parameter_count") != int(
                task["vocabulary_size"]
            ) * int(task["input_dim"]) + 4 * (expected_width + 1):
                issues.append(f"{run_id} parameter_count mismatch")
            input_dim = int(task["input_dim"])
            state_elements = (
                raw
                if item["method"] in {"exact", "gaussian"}
                else input_dim + input_dim * (input_dim - 1) // 2
                if item["method"] == "ts"
                else int(expected_width)
            )
            if record.get("state_size_bytes") != state_elements * 4:
                issues.append(
                    f"{run_id} state_size_bytes differs from actual core state shape"
                )
            for field in (
                "feature_extraction_seconds",
                "training_seconds",
                "evaluation_seconds",
                "runtime_seconds",
            ):
                value = record.get(field)
                if not isinstance(value, (int, float)) or float(value) < 0:
                    issues.append(f"{run_id} {field} missing or invalid")
            if record.get("peak_memory_bytes") is None and not record.get(
                "missing_metric_reasons", {}
            ).get("peak_memory_bytes"):
                issues.append(
                    f"{run_id} peak_memory_bytes null without a reason"
                )
            pushed = record.get("pushed_sha")
            if not isinstance(pushed, str) or len(pushed) != 40:
                issues.append(f"{run_id} pushed_sha invalid")
        if record.get("status") == "FAILED":
            error = record.get("error_details")
            if not isinstance(error, dict) or not all(
                error.get(key)
                for key in (
                    "type",
                    "message",
                    "traceback",
                    "failed_phase",
                    "failed_at",
                    "resources_at_failure",
                )
            ):
                issues.append(f"{run_id} failure record incomplete")
        if record.get("status") == "PENDING":
            if not str(record.get("reason") or "").strip():
                issues.append(f"{run_id} pending reason missing")
            eta = record.get("eta")
            try:
                if not eta or str(eta).startswith("unavailable"):
                    raise ValueError("no credible eta")
                from datetime import datetime

                datetime.fromisoformat(str(eta).replace("Z", "+00:00"))
            except Exception:
                pass
        pushed = record.get("pushed_sha")
        if not isinstance(pushed, str) or len(pushed) != 40:
            issues.append(f"{run_id} pushed_sha invalid")
        if len(issues) != before:
            invalid.append(run_id)
    for run_id in records:
        if run_id not in expected:
            issues.append(f"unexpected run record {run_id}")
            invalid.append(run_id)
    events, lines = read_events()
    for run_id, record in records.items():
        event_status = events.get(run_id)
        if event_status and event_status != record.get("status"):
            issues.append(
                f"{run_id} progress.log status {event_status} differs from JSON {record.get('status')}"
            )
            if run_id not in invalid:
                invalid.append(run_id)
        if not event_status:
            issues.append(f"{run_id} has no state event in progress.log")
            if run_id not in invalid:
                invalid.append(run_id)
    unaccounted = expected_count - sum(counts.values())
    if unaccounted < 0:
        issues.append("accounted status total exceeds planned candidate count")
    duplicate_ids = duplicate_run_ids
    pending_without_reason = sum(
        1
        for r in records.values()
        if r.get("status") == "PENDING"
        and not str(r.get("reason") or "").strip()
    )
    pending_without_eta = sum(
        1
        for r in records.values()
        if r.get("status") == "PENDING"
        and (not r.get("eta") or str(r.get("eta")).startswith("unavailable"))
    )
    record_issue_count = len(issues)

    initial_match = next(
        (
            re.search(r"initial_checkout .*local_sha=([0-9a-f]{40})", line)
            for line in lines
            if "initial_checkout" in line
        ),
        None,
    )
    initial_sha = initial_match.group(1) if initial_match else None
    try:
        origin_url = command(["git", "remote", "get-url", "origin"])
        branch = command(["git", "branch", "--show-current"])
        head = command(["git", "rev-parse", "HEAD"])
        remote_info = command(
            ["git", "ls-remote", "--symref", "origin", "HEAD"]
        )
        remote_head_match = re.search(
            r"^([0-9a-f]{40})\s+HEAD$", remote_info, re.MULTILINE
        )
        remote_branch_match = re.search(
            r"ref: refs/heads/(\S+)\s+HEAD", remote_info
        )
        remote_sha = remote_head_match.group(1) if remote_head_match else None
        remote_branch = (
            remote_branch_match.group(1) if remote_branch_match else None
        )
    except Exception as exc:
        origin_url, branch, head, remote_sha, remote_branch = (
            None,
            None,
            None,
            None,
            None,
        )
        issues.append(f"remote Git audit failed: {type(exc).__name__}: {exc}")
    # Preserve the leading XY status columns on the first line; command()
    # strips surrounding whitespace and would otherwise shift its path slice.
    status_text = subprocess.check_output(
        ["git", "status", "--porcelain=v1", "--untracked-files=all"],
        cwd=ROOT,
        text=True,
    ).rstrip("\r\n")
    changed_status_paths = []
    unauthorized_deleted = []
    for line in status_text.splitlines():
        if len(line) > 3:
            path = line[3:].replace("\\", "/")
            if " -> " in path:
                path = path.split(" -> ", 1)[1]
            changed_status_paths.append(path)
            if "D" in line[:2] and not path.startswith("experiments/sweep/"):
                unauthorized_deleted.append(path)
    unauthorized = [
        path
        for path in changed_status_paths
        if not path.startswith("experiments/sweep/")
    ]
    name_status = ""
    if initial_sha:
        try:
            name_status = command(
                ["git", "diff", "--name-status", f"{initial_sha}..HEAD"]
            )
        except Exception as exc:
            issues.append(f"could not compare initial SHA: {exc}")
    committed_changes = []
    if name_status:
        for line in name_status.splitlines():
            state, _, path = line.partition("\t")
            committed_changes.append((state, path.replace("\\", "/")))
    added_files: list[str] = []
    modified_files: list[str] = []
    deleted_files: list[str] = []
    if initial_sha:
        initial_paths = set(
            command(
                ["git", "ls-tree", "-r", "--name-only", initial_sha]
            ).splitlines()
        )
        current_paths = set(
            command(
                [
                    "git",
                    "ls-files",
                    "--cached",
                    "--others",
                    "--exclude-standard",
                ]
            ).splitlines()
        )
        added_files = sorted(current_paths - initial_paths)
        deleted_files = sorted(initial_paths - current_paths)
        modified_files = sorted(
            {path for state, path in committed_changes if state.startswith("M")}
        )
        working_diff = command(["git", "diff", "--name-only", "HEAD"])
        cached_diff = command(["git", "diff", "--cached", "--name-only"])
        modified_files = sorted(
            set(modified_files)
            | set(working_diff.splitlines())
            | set(cached_diff.splitlines())
        )
    checkpoint_shas = set(
        re.findall(
            r"\bGIT_CHECKPOINT .*?pushed_sha=([0-9a-f]{40})", "\n".join(lines)
        )
    )
    other_researcher_commits = []
    if initial_sha:
        try:
            commit_shas = command(
                ["git", "rev-list", "--reverse", f"{initial_sha}..HEAD"]
            ).splitlines()
            for sha in commit_shas:
                details = _commit_details(sha)
                if sha not in checkpoint_shas:
                    other_researcher_commits.append(details)
                    continue
                for change in details["changes"]:
                    path = change["path"]
                    if not path.startswith("experiments/sweep/"):
                        unauthorized.append(path)
                        if change["status"].startswith("D"):
                            unauthorized_deleted.append(path)
        except Exception as exc:
            issues.append(
                f"could not classify commits since initial SHA: {type(exc).__name__}: {exc}"
            )
    remote_ahead_commits = []
    if head and remote_sha and head != remote_sha:
        try:
            ahead_shas = command(
                ["git", "rev-list", "--reverse", f"{head}..{remote_sha}"]
            ).splitlines()
            remote_ahead_commits = [_commit_details(sha) for sha in ahead_shas]
        except Exception as exc:
            issues.append(
                f"could not inspect commits after local HEAD on remote: {type(exc).__name__}: {exc}"
            )
    remote_ok = bool(
        remote_sha
        and head == remote_sha
        and branch == "main"
        and remote_branch == "main"
    )
    repo_ok = bool(
        origin_url
        == "https://github.com/AbyssGG/Keyless-Sequence-Kernel-Based-Learning.git"
        and remote_ok
        and not unauthorized
        and not unauthorized_deleted
    )
    if unauthorized:
        issues.append(
            "unauthorized changes: " + ", ".join(sorted(set(unauthorized)))
        )
    if unauthorized_deleted:
        issues.append(
            "unauthorized deleted files: "
            + ", ".join(sorted(set(unauthorized_deleted)))
        )
    if not remote_ok:
        issues.append(
            "remote verification is not equal to local HEAD on default branch main"
        )

    run_shas = sorted(
        {
            str(r.get("pushed_sha"))
            for r in records.values()
            if r.get("pushed_sha")
        }
    )
    provenance_bad = [
        sha
        for sha in run_shas
        if sha not in checkpoint_shas
        or not remote_sha
        or not _reachable(sha, remote_sha)
    ]
    provenance_issues = []
    if provenance_bad:
        message = (
            "run pushed SHA(s) are not verified ancestors of the current remote: "
            + ",".join(provenance_bad)
        )
        issues.append(message)
        provenance_issues.append(message)
    data_issues = sorted(set(issues[:record_issue_count] + provenance_issues))
    repository_issues = sorted(set(issues[record_issue_count:]))
    data_ok = (
        not data_issues
        and not invalid
        and not missing
        and unaccounted == 0
        and duplicate_ids == 0
    )
    return {
        "planned": expected_count,
        "counts": counts,
        "unaccounted": max(0, unaccounted),
        "invalid_runs": len(set(invalid)),
        "duplicate_current_run_ids": duplicate_ids,
        "missing_run_files": len(missing),
        "pending_without_reason": pending_without_reason,
        "pending_without_eta": pending_without_eta,
        "issues": sorted(set(issues)),
        "data_issues": data_issues,
        "repository_issues": repository_issues,
        "data_integrity_status": "PASS" if data_ok else "FAIL",
        "repository_integrity_status": "PASS" if repo_ok else "FAIL",
        "remote_verification_status": "PASS" if remote_ok else "FAIL",
        "repository": {
            "origin_url": origin_url,
            "branch": branch,
            "initial_sha": initial_sha,
            "head_sha": head,
            "remote_default_branch": remote_branch,
            "remote_sha": remote_sha,
            "unauthorized_changes": sorted(set(unauthorized)),
            "unauthorized_deleted_files": sorted(set(unauthorized_deleted)),
            "other_researcher_commits": other_researcher_commits,
            "remote_ahead_commits": remote_ahead_commits,
            "committed_changes": committed_changes,
            "added_files": added_files,
            "modified_files": modified_files,
            "deleted_files": deleted_files,
            "worktree_clean": not bool(status_text),
        },
        "verified_pushed_shas": run_shas,
        "pushed_sha_provenance_issues": provenance_bad,
        "records": records,
        "candidates": expected,
    }


def main() -> None:
    matrix, matrix_sha = load_matrix()
    result = audit(matrix, matrix_sha)
    public = {
        key: value
        for key, value in result.items()
        if key not in {"records", "candidates"}
    }
    print(json.dumps(public, indent=2, ensure_ascii=False, default=str))
    ok = (
        result["data_integrity_status"] == "PASS"
        and result["repository_integrity_status"] == "PASS"
        and result["remote_verification_status"] == "PASS"
        and not result["counts"]["PENDING"]
    )
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
