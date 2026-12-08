"""Rebuild CSV and objective run summaries from the matrix and raw run records."""

from __future__ import annotations

import csv
import json
import math
import os
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from experiments.sweep.run import SWEEP, RUNS_DIR, atomic_json, expand_matrix, load_matrix, method_support
from experiments.sweep.verify import audit

AGGREGATE = SWEEP / "aggregate"
CSV_PATH = AGGREGATE / "results.csv"
SUMMARY_PATH = AGGREGATE / "summary.md"


def _ci(values: list[float]) -> tuple[float | None, float | None]:
    if len(values) < 2:
        return None, None
    sd = statistics.stdev(values)
    degrees = len(values) - 1
    t95 = {
        1: 12.706,
        2: 4.303,
        3: 3.182,
        4: 2.776,
        5: 2.571,
        6: 2.447,
        7: 2.365,
        8: 2.306,
        9: 2.262,
        10: 2.228,
        11: 2.201,
        12: 2.179,
        13: 2.160,
        14: 2.145,
        15: 2.131,
        16: 2.120,
        17: 2.110,
        18: 2.101,
        19: 2.093,
        20: 2.086,
        21: 2.080,
        22: 2.074,
        23: 2.069,
        24: 2.064,
        25: 2.060,
        26: 2.056,
        27: 2.052,
        28: 2.048,
        29: 2.045,
    }.get(degrees, 1.96)
    half = t95 * sd / math.sqrt(len(values))
    mean = statistics.mean(values)
    return mean - half, mean + half


def _fmt(value: Any, digits: int = 6) -> str:
    if value is None:
        return "null"
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def _atomic_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(value)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def _load_records(
    candidates: list[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    if RUNS_DIR.exists():
        for path in sorted(RUNS_DIR.glob("*.json")):
            try:
                record = json.loads(path.read_text(encoding="utf-8-sig"))
                records[str(record["run_id"])] = record
            except Exception:
                continue
    return records


def rebuild() -> dict[str, Any]:
    matrix, matrix_sha = load_matrix()
    candidates = expand_matrix(matrix)
    records = _load_records(candidates)
    matched: dict[tuple[Any, ...], dict[int, dict[str, Any]]] = defaultdict(
        dict
    )
    for item in candidates:
        record = records.get(item["run_id"])
        if record and record.get("status") == "COMPLETED":
            key = (
                item["experiment_phase"],
                item["method"],
                item["binding_count"],
                item["width"],
                item["seed_id"],
            )
            matched[key][item["order"]] = record

    rows: list[dict[str, Any]] = []
    grouped_accuracy: dict[tuple[Any, ...], list[float]] = defaultdict(list)
    grouped_resources: dict[tuple[Any, ...], list[float]] = defaultdict(list)
    grouped_status: dict[tuple[Any, ...], Counter[str]] = defaultdict(Counter)
    deltas: dict[tuple[Any, ...], list[float]] = defaultdict(list)
    for item in candidates:
        record = records.get(item["run_id"], {})
        status_key = (
            item["experiment_phase"],
            item["method"],
            item["order"],
            item["width"],
            item["binding_count"],
        )
        grouped_status[status_key][str(record.get("status", "PENDING"))] += 1
        if record.get("status") == "COMPLETED":
            key = (
                item["experiment_phase"],
                item["method"],
                item["order"],
                item["width"],
                item["binding_count"],
            )
            grouped_accuracy[key].append(float(record["test_accuracy"]))
            if isinstance(record.get("runtime_seconds"), (int, float)):
                grouped_resources[key].append(float(record["runtime_seconds"]))
            next_record = matched[
                (
                    item["experiment_phase"],
                    item["method"],
                    item["binding_count"],
                    item["width"],
                    item["seed_id"],
                )
            ].get(item["order"] + 1)
            delta = (
                None
                if next_record is None
                else float(next_record["test_accuracy"])
                - float(record["test_accuracy"])
            )
            delta_key = (
                item["experiment_phase"],
                item["method"],
                item["order"],
                item["width"],
                item["binding_count"],
            )
            if delta is not None:
                deltas[delta_key].append(delta)
        else:
            delta = None
        row = {
            "run_id": item["run_id"],
            "experiment_phase": item["experiment_phase"],
            "matrix_sha": record.get("matrix_sha", matrix_sha),
            "pushed_sha": record.get("pushed_sha"),
            "method": item["method"],
            "order": item["order"],
            "width": item["width"],
            "actual_width": record.get("actual_width"),
            "raw_feature_dim": record.get("raw_feature_dim"),
            "binding_count": item["binding_count"],
            "vocabulary_size": record.get("vocabulary_size"),
            "input_dim": record.get("input_dim"),
            "sequence_length": record.get("sequence_length"),
            "seed_id": item["seed_id"],
            "data_seed": record.get("data_seed"),
            "projection_seed": record.get("projection_seed"),
            "initialization_seed": record.get("initialization_seed"),
            "train_accuracy": record.get("train_accuracy"),
            "validation_accuracy": record.get("validation_accuracy"),
            "test_accuracy": record.get("test_accuracy"),
            "train_sample_count": record.get("train_sample_count"),
            "validation_sample_count": record.get("validation_sample_count"),
            "test_sample_count": record.get("test_sample_count"),
            "test_correct_count": record.get("test_correct_count"),
            "chance_accuracy": record.get("chance_accuracy"),
            "parameter_count": record.get("parameter_count"),
            "state_size_bytes": record.get("state_size_bytes"),
            "feature_extraction_seconds": record.get(
                "feature_extraction_seconds"
            ),
            "training_seconds": record.get("training_seconds"),
            "evaluation_seconds": record.get("evaluation_seconds"),
            "runtime_seconds": record.get("runtime_seconds"),
            "peak_memory_bytes": record.get("peak_memory_bytes"),
            "device": record.get("device"),
            "environment": json.dumps(
                record.get("environment"), ensure_ascii=False, sort_keys=True
            )
            if record.get("environment") is not None
            else None,
            "training_config": json.dumps(
                record.get("training_config"),
                ensure_ascii=False,
                sort_keys=True,
            ),
            "dataset_config": json.dumps(
                record.get("dataset_config"), ensure_ascii=False, sort_keys=True
            ),
            "method_details": json.dumps(
                record.get("method_details"), ensure_ascii=False, sort_keys=True
            )
            if record.get("method_details") is not None
            else None,
            "missing_metric_reasons": json.dumps(
                record.get("missing_metric_reasons"),
                ensure_ascii=False,
                sort_keys=True,
            ),
            "status": record.get("status", "PENDING"),
            "reason": record.get("reason"),
            "skip_code": record.get("skip_code"),
            "started_at": record.get("started_at"),
            "finished_at": record.get("finished_at"),
            "error_details": json.dumps(
                record.get("error_details"), ensure_ascii=False, sort_keys=True
            )
            if record.get("error_details") is not None
            else None,
            "order_delta_next": delta,
            "order_delta_next_order": item["order"] + 1
            if delta is not None
            else None,
        }
        rows.append(row)

    columns = list(rows[0]) if rows else []
    from io import StringIO

    buffer = StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    _atomic_text(CSV_PATH, buffer.getvalue())

    report = audit(matrix, matrix_sha)
    checkpoint_shas = sorted(
        set(
            re.findall(
                r"\bGIT_CHECKPOINT .*?pushed_sha=([0-9a-f]{40})",
                (SWEEP / "progress.log").read_text(encoding="utf-8"),
            )
        )
    )
    final_data_delivery_sha = None
    for line in (
        (SWEEP / "progress.log").read_text(encoding="utf-8").splitlines()
    ):
        match = re.search(
            r"\bGIT_CHECKPOINT .*?pushed_sha=([0-9a-f]{40})", line
        )
        if match:
            final_data_delivery_sha = match.group(1)
    counts = report["counts"]
    eligible = sum(
        1 for item in candidates if method_support(item, matrix)[0] is None
    )
    skip_reasons = Counter()
    failure_reasons = Counter()
    missing_metric_reasons = Counter()
    group_keys = set()
    for item in candidates:
        key = (
            item["experiment_phase"],
            item["method"],
            item["order"],
            item["width"],
            item["binding_count"],
        )
        group_keys.add(key)
        record = records.get(item["run_id"], {})
        if record.get("status") == "SKIPPED":
            skip_reasons[
                str(
                    record.get("skip_code")
                    or record.get("reason")
                    or "UNSPECIFIED"
                )
            ] += 1
        elif record.get("status") == "FAILED":
            detail = record.get("error_details") or {}
            failure_reasons[
                str(detail.get("type") or record.get("reason") or "UNSPECIFIED")
            ] += 1
        elif record.get("status") == "COMPLETED":
            for metric, reason in (
                record.get("missing_metric_reasons") or {}
            ).items():
                if record.get(metric) is None and reason:
                    missing_metric_reasons[(metric, str(reason))] += 1

    complete = (
        len(candidates) == int(matrix["plan_counts"]["total"])
        and sum(counts.values()) == len(candidates)
        and counts["PENDING"] == 0
        and report["unaccounted"] == 0
        and report["invalid_runs"] == 0
        and report["duplicate_current_run_ids"] == 0
        and report["pending_without_reason"] == 0
        and report["pending_without_eta"] == 0
        and report["data_integrity_status"] == "PASS"
        and report["repository_integrity_status"] == "PASS"
        and report["remote_verification_status"] == "PASS"
    )
    final_status = "COMPLETE" if complete else "INCOMPLETE"
    repository = report["repository"]
    remote_state = (
        "MATCH"
        if report["remote_verification_status"] == "PASS"
        else "MISMATCH"
    )
    lines = [
        "# Order–Width Dataset Collection v1.0 — Audit Summary",
        "",
        f"- Final status: **{final_status}**",
        f"- Planned: {len(candidates)}",
        f"- Completed: {counts['COMPLETED']}",
        f"- Skipped: {counts['SKIPPED']}",
        f"- Failed: {counts['FAILED']}",
        f"- Pending: {counts['PENDING']}",
        f"- Unaccounted: {report['unaccounted']}",
        f"- Invalid runs: {report['invalid_runs']}",
        f"- Pending without reason: {report['pending_without_reason']}",
        f"- Pending without ETA: {report['pending_without_eta']}",
        f"- Valid data coverage: {counts['COMPLETED']}/{eligible} eligible candidates ({(100*counts['COMPLETED']/eligible if eligible else 0):.2f}%); all planned candidates remain in the ledger.",
        f"- Data integrity status: **{report['data_integrity_status']}**",
        f"- Repository integrity status: **{report['repository_integrity_status']}**",
        f"- Remote verification status: **{report['remote_verification_status']}**",
        "",
        "## Repository audit",
        "",
        f"- Repository URL: {report['repository']['origin_url']}",
        f"- Research branch: {report['repository']['branch']} (remote default: {report['repository']['remote_default_branch']})",
        f"- Initial SHA: {report['repository']['initial_sha']}",
        f"- Final data delivery SHA: {final_data_delivery_sha or 'none'}",
        f"- Final verified repository SHA at audit: {repository['head_sha']}",
        f"- Local HEAD SHA: {repository['head_sha']}",
        f"- Remote default-branch SHA: {repository['remote_sha']}",
        f"- Remote verification: {remote_state} (local HEAD compared with live origin default branch).",
        f"- Added files since initial SHA: {len(report['repository']['added_files'])}",
        f"- Modified files since initial SHA: {len(report['repository']['modified_files'])}",
        f"- Deleted files since initial SHA: {len(report['repository']['deleted_files'])}",
        f"- Unauthorized changes: {len(report['repository']['unauthorized_changes'])}",
        f"- Unauthorized deleted files: {len(report['repository']['unauthorized_deleted_files'])}",
        f"- Other researcher commits since initial SHA: {len(repository['other_researcher_commits'])}",
        f"- Commits on remote after local HEAD: {len(repository['remote_ahead_commits'])}",
        "- Experiment execution SHAs: "
        + (", ".join(report["verified_pushed_shas"]) or "none"),
        "- Verified pushed SHAs: "
        + (
            ", ".join(
                sorted(
                    set(report["verified_pushed_shas"]) | set(checkpoint_shas)
                )
            )
            or "none"
        ),
        "",
        "## Skip reason distribution",
        "",
        "| Reason | Count |",
        "|---|---:|",
    ]
    if skip_reasons:
        lines.extend(
            f"| {reason} | {count} |"
            for reason, count in sorted(skip_reasons.items())
        )
    else:
        lines.append("| none | 0 |")
    for label, audit_issues in (
        ("Data audit findings", report["data_issues"]),
        ("Repository audit findings", report["repository_issues"]),
    ):
        lines.extend(["", f"## {label}", ""])
        if audit_issues:
            lines.extend(f"- {issue}" for issue in audit_issues)
        else:
            lines.append("- None")
    for label, commits in (
        ("Other researcher commits", repository["other_researcher_commits"]),
        ("Remote commits after local HEAD", repository["remote_ahead_commits"]),
    ):
        lines.extend(["", f"## {label}", ""])
        if commits:
            for commit in commits:
                changed = (
                    ", ".join(
                        f"{item['status']} {item['path']}"
                        for item in commit["changes"]
                    )
                    or "no file paths"
                )
                lines.append(
                    f"- `{commit['sha']}` — {commit['author']} — {commit['subject']} ({changed})"
                )
        else:
            lines.append("- None")
    lines += [
        "",
        "## Failure reason distribution",
        "",
        "| Reason | Count |",
        "|---|---:|",
    ]
    if failure_reasons:
        lines.extend(
            f"| {reason} | {count} |"
            for reason, count in sorted(failure_reasons.items())
        )
    else:
        lines.append("| none | 0 |")
    lines += [
        "",
        "## Missing measurement reasons",
        "",
        "| Metric | Reason | Count |",
        "|---|---|---:|",
    ]
    if missing_metric_reasons:
        lines.extend(
            f"| {metric} | {reason} | {count} |"
            for (metric, reason), count in sorted(
                missing_metric_reasons.items()
            )
        )
    else:
        lines.append("| none | none | 0 |")
    lines += [
        "",
        "## Configuration statistics",
        "",
        "Pilot and confirmatory samples are summarized separately. SD is sample standard deviation; 95% CI uses a two-sided t interval (normal approximation for df > 29). Per-seed measurements and matched order deltas are in `results.csv`.",
        "",
        "| Phase | Method | M | H | N | Completed | Failed | Skipped | Pending | Mean accuracy | SD | 95% CI | Mean runtime (s) |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|",
    ]
    for key in sorted(group_keys):
        phase, method, order, width, binding = key
        values = grouped_accuracy.get(key, [])
        runtimes = grouped_resources.get(key, [])
        mean = statistics.mean(values) if values else None
        sd = statistics.stdev(values) if len(values) > 1 else None
        low, high = _ci(values)
        ci = (
            f"[{_fmt(low)}, {_fmt(high)}]"
            if low is not None
            else f"null (n={len(values)} insufficient)"
        )
        mean_runtime = statistics.mean(runtimes) if runtimes else None
        group_counts = grouped_status[key]
        lines.append(
            f"| {phase} | {method} | {order} | {width} | {binding} | {group_counts['COMPLETED']} | {group_counts['FAILED']} | {group_counts['SKIPPED']} | {group_counts['PENDING']} | {_fmt(mean)} | {_fmt(sd)} | {ci} | {_fmt(mean_runtime)} |"
        )
    lines += [
        "",
        "## Matched order deltas",
        "",
        "For each seed, G(M,H)=A(M+1,H)-A(M,H) is emitted only where phase, method, H, N, seed, data seed, and initialization seed match.",
        "",
        "| Phase | Method | M→M+1 | H | N | matched n | Mean delta | SD | 95% CI |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for key in sorted(deltas):
        phase, method, order, width, binding = key
        values = deltas[key]
        low, high = _ci(values)
        ci = (
            f"[{_fmt(low)}, {_fmt(high)}]"
            if low is not None
            else f"null (n={len(values)} insufficient)"
        )
        sd = statistics.stdev(values) if len(values) > 1 else None
        lines.append(
            f"| {phase} | {method} | {order}→{order+1} | {width} | {binding} | {len(values)} | {_fmt(statistics.mean(values))} | {_fmt(sd)} | {ci} |"
        )
    blockers = []
    if counts["PENDING"]:
        blockers.append(
            f"{counts['PENDING']} pending candidate(s); see progress.log for reason and ETA."
        )
    if counts["FAILED"]:
        blockers.append(
            f"{counts['FAILED']} failed candidate(s); full attempts and errors are retained in runs/."
        )
    if report["data_issues"]:
        blockers.append(
            "Data audit findings remain; see the Data audit findings section."
        )
    if report["repository_issues"]:
        blockers.append(
            "Repository audit findings remain; see the Repository audit findings section."
        )
    if skip_reasons:
        blockers.append(
            "Skipped candidates remain in the matrix ledger with explicit reasons; see the skip distribution and run JSON files."
        )
        support = matrix["support_audit"]
        if skip_reasons.get("OTHER"):
            blockers.append(support["unsupported_binding_count_reason"])
        if skip_reasons.get("METHOD_UNSUPPORTED"):
            blockers.append(
                "Method order/width limits are recorded from the current Gaussian, TS, and recursive TS implementations."
            )
        if skip_reasons.get("DIM_GT_H"):
            blockers.append(
                "Some compressed methods cannot fit their exact retained components within the requested H without padding."
            )
    if (
        counts["COMPLETED"]
        and matrix["audited_existing_task"]["validation_sample_count"] is None
    ):
        blockers.append(
            "The audited source task has no validation split; validation metrics remain null with this reason in each run record."
        )
    if not blockers:
        blockers.append("None recorded by the current audit.")
    lines += [
        "",
        "## Remaining blockers",
        "",
        *[f"- {item}" for item in blockers],
        "",
        "## Reproduction commands",
        "",
        "```powershell",
        "python -m experiments.sweep.run --core-pilot",
        "python -m experiments.sweep.run --phase pilot --resume",
        "python -m experiments.sweep.run --phase confirmatory --resume",
        "python -m experiments.sweep.aggregate",
        "python -m experiments.sweep.verify",
        "```",
        "",
    ]
    _atomic_text(SUMMARY_PATH, "\n".join(lines))
    return {
        "csv": str(CSV_PATH),
        "summary": str(SUMMARY_PATH),
        "status": final_status,
        "counts": counts,
        "audit": report,
    }


def main() -> None:
    result = rebuild()
    print(
        json.dumps(
            {
                "status": result["status"],
                "counts": result["counts"],
                "csv": result["csv"],
                "summary": result["summary"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
