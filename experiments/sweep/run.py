"""Execute and persist the Order–Width candidate matrix."""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import threading
import time
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import torch
from torch import nn

from experiments.synthetic.associative_recall_one_hot import make_dataset
from experiments.synthetic.recursive_signature3_tensorsketch import RecursiveSignature3TensorSketch
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import SelectiveTensorSketchCore

ROOT = Path(__file__).resolve().parents[2]
SWEEP = Path(__file__).resolve().parent
MATRIX_PATH = SWEEP / "matrix.yaml"
RUNS_DIR = SWEEP / "runs"
LOG_PATH = SWEEP / "progress.log"


def utc_now() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def append_log(message: str) -> None:
    with LOG_PATH.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(f"[{utc_now()}] {message}\n")
        stream.flush()
        os.fsync(stream.fileno())


def atomic_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def load_matrix() -> tuple[dict[str, Any], str]:
    raw = MATRIX_PATH.read_bytes()
    return json.loads(raw.decode("utf-8-sig")), hashlib.sha256(raw).hexdigest()


def raw_feature_dim(input_dim: int, order: int) -> int:
    return sum(input_dim**level for level in range(order + 1))


def expand_matrix(matrix: dict[str, Any]) -> list[dict[str, Any]]:
    candidates: list[dict[str, Any]] = []
    task = matrix["audited_existing_task"]
    input_dim = int(task["input_dim"])
    for order in matrix["order"]:
        for binding_count in matrix["binding_count"]:
            for phase, seed_ids in matrix["seeds"].items():
                for seed_id in seed_ids:
                    candidates.append(
                        {
                            "experiment_phase": phase,
                            "order": int(order),
                            "width": raw_feature_dim(input_dim, int(order)),
                            "binding_count": int(binding_count),
                            "method": "exact",
                            "seed_id": int(seed_id),
                            "width_source": "actual full signature width",
                        }
                    )
        for method in matrix["methods"]["compressed"]:
            for width in matrix["width"]:
                for binding_count in matrix["binding_count"]:
                    for phase, seed_ids in matrix["seeds"].items():
                        for seed_id in seed_ids:
                            candidates.append(
                                {
                                    "experiment_phase": phase,
                                    "order": int(order),
                                    "width": int(width),
                                    "binding_count": int(binding_count),
                                    "method": str(method),
                                    "seed_id": int(seed_id),
                                    "width_source": "matrix candidate width",
                                }
                            )
    for item in candidates:
        item["run_id"] = (
            f"M{item['order']}-H{item['width']}-N{item['binding_count']}-"
            f"{item['method']}-seed{item['seed_id']}"
        )
    return candidates


def method_support(
    candidate: dict[str, Any], matrix: dict[str, Any]
) -> tuple[str | None, str | None, int | None]:
    task = matrix["audited_existing_task"]
    input_dim = int(task["input_dim"])
    order = int(candidate["order"])
    width = int(candidate["width"])
    if int(candidate["binding_count"]) != int(task["binding_count_supported"]):
        reason = (
            "OTHER: Existing associative-recall generators support exactly four bindings; "
            f"changing the task definition to generate N={candidate['binding_count']} was not authorized."
        )
        return "OTHER", reason, None
    raw_dim = raw_feature_dim(input_dim, order)
    method = candidate["method"]
    if method == "exact":
        return None, None, None
    if method == "gaussian":
        if width > raw_dim:
            return (
                "METHOD_UNSUPPORTED",
                (
                    "The audited Gaussian readout projection rejects H greater than the raw signature feature dimension."
                ),
                None,
            )
        return None, None, None
    if method == "ts":
        if order != 2:
            return (
                "METHOD_UNSUPPORTED",
                "SelectiveTensorSketchCore is implemented for signature order 2 only.",
                None,
            )
        base = 1 + input_dim + input_dim * (input_dim - 1) // 2
        sketch_width = width - base
        if sketch_width <= 0:
            return (
                "DIM_GT_H",
                (
                    f"The exact retained TS components require {base} features before a positive sketch can fit H={width}."
                ),
                None,
            )
        return None, None, sketch_width
    if method == "recursive_ts":
        if order != 3:
            return (
                "METHOD_UNSUPPORTED",
                "RecursiveSignature3TensorSketch implements signature order 3 only.",
                None,
            )
        base = 1 + input_dim + input_dim**2
        sketch_width = width - base
        if sketch_width <= 0:
            return (
                "DIM_GT_H",
                (
                    f"The exact retained recursive TS levels require {base} features before a positive sketch can fit H={width}."
                ),
                None,
            )
        return None, None, sketch_width
    return "METHOD_UNSUPPORTED", f"Unknown method {method}.", None


def seed_values(
    candidate: dict[str, Any], matrix: dict[str, Any], sketch_width: int | None
) -> dict[str, int | None]:
    derivation = matrix["audited_implementations"]["seed_derivation"]
    seed_id = int(candidate["seed_id"])
    data_seed = int(derivation["data_seed_base"]) + seed_id
    init_seed = data_seed + int(derivation["initialization_offset"])
    method = candidate["method"]
    if method == "exact":
        projection_seed = None
    else:
        offset = int(derivation["projection_seed_offsets"][method])
        suffix = (
            int(candidate["width"])
            if method == "gaussian"
            else (
                int(sketch_width)
                if method == "recursive_ts" and sketch_width is not None
                else 0
            )
        )
        projection_seed = data_seed + offset + suffix
    return {
        "data_seed": data_seed,
        "projection_seed": projection_seed,
        "initialization_seed": init_seed,
    }


def expected_actual_width(
    candidate: dict[str, Any], input_dim: int, sketch_width: int | None
) -> int | None:
    method = candidate["method"]
    if method in {"exact", "gaussian"}:
        return int(candidate["width"])
    if sketch_width is None:
        return None
    if method == "ts":
        return 1 + input_dim + input_dim * (input_dim - 1) // 2 + sketch_width
    if method == "recursive_ts":
        return 1 + input_dim + input_dim**2 + sketch_width
    return None


def candidate_record(
    candidate: dict[str, Any],
    matrix: dict[str, Any],
    matrix_sha: str,
    pushed_sha: str,
    status: str,
    reason: str | None,
    skip_code: str | None = None,
    eta: str | None = None,
) -> dict[str, Any]:
    task = matrix["audited_existing_task"]
    support_code, support_detail, sketch_width = method_support(
        candidate, matrix
    )
    seeds = seed_values(candidate, matrix, sketch_width)
    task_supported = int(candidate["binding_count"]) == int(
        task["binding_count_supported"]
    )
    raw_dim = raw_feature_dim(int(task["input_dim"]), int(candidate["order"]))
    known_width = expected_actual_width(
        candidate, int(task["input_dim"]), sketch_width
    )
    return {
        "schema_version": int(matrix["schema_version"]),
        "run_id": candidate["run_id"],
        "experiment_phase": candidate["experiment_phase"],
        "matrix_sha": matrix_sha,
        "pushed_sha": pushed_sha,
        "method": candidate["method"],
        "order": int(candidate["order"]),
        "width": int(candidate["width"]),
        "actual_width": known_width if status == "COMPLETED" else None,
        "raw_feature_dim": raw_dim,
        "binding_count": int(candidate["binding_count"]),
        "vocabulary_size": int(task["vocabulary_size"])
        if task_supported
        else None,
        "input_dim": int(task["input_dim"]) if task_supported else None,
        "sequence_length": int(task["sequence_length"])
        if task_supported
        else None,
        "seed_id": int(candidate["seed_id"]),
        **seeds,
        "training_config": dict(task["training"]),
        "dataset_config": {
            "source": task["source"],
            "key_ids": task["key_ids"] if task_supported else None,
            "value_ids": task["value_ids"] if task_supported else None,
            "query_marker_id": task["query_marker_id"]
            if task_supported
            else None,
            "train_mapping_count": task["train_mapping_count"]
            if task_supported
            else None,
            "validation_mapping_count": task["validation_mapping_count"],
            "test_mapping_count": task["test_mapping_count"]
            if task_supported
            else None,
            "train_sample_count": task["train_sample_count"]
            if task_supported
            else None,
            "validation_sample_count": task["validation_sample_count"],
            "test_sample_count": task["test_sample_count"]
            if task_supported
            else None,
            "mapping_split": task["mapping_split"],
            "validation_policy": task["validation_policy"],
            "test_label_access_for_training": False,
        },
        "train_accuracy": None,
        "validation_accuracy": None,
        "test_accuracy": None,
        "train_sample_count": None,
        "validation_sample_count": None,
        "test_sample_count": None,
        "test_correct_count": None,
        "chance_accuracy": float(task["chance_accuracy"]),
        "parameter_count": None,
        "state_size_bytes": None,
        "feature_extraction_seconds": None,
        "training_seconds": None,
        "evaluation_seconds": None,
        "runtime_seconds": None,
        "peak_memory_bytes": None,
        "device": None,
        "environment": None,
        "status": status,
        "reason": (
            reason
            if skip_code == "OTHER"
            else (skip_code if skip_code else reason)
        ),
        "skip_detail": support_detail if skip_code else None,
        "skip_code": skip_code,
        "started_at": None,
        "finished_at": None,
        "error_details": None,
        "eta": eta,
        "missing_metric_reasons": {
            "actual_width": "run not completed"
            if status == "PENDING"
            else (
                support_detail
                or "unsupported candidate has no measured output width"
            ),
            "projection_seed": "exact method uses no random projection"
            if candidate["method"] == "exact"
            else None,
            "train_accuracy": "run not completed",
            "validation_accuracy": task["validation_policy"],
            "test_accuracy": "run not completed",
            "train_sample_count": "run not completed"
            if task_supported
            else support_detail,
            "validation_sample_count": task["validation_policy"],
            "test_sample_count": "run not completed"
            if task_supported
            else support_detail,
            "test_correct_count": "run not completed",
            "parameter_count": "run not completed",
            "state_size_bytes": "run not completed",
            "feature_extraction_seconds": "run not completed",
            "training_seconds": "run not completed",
            "evaluation_seconds": "run not completed",
            "runtime_seconds": "run not completed",
            "peak_memory_bytes": "run not completed",
        },
        "support_audit": {
            "supported": support_code is None,
            "skip_code": support_code,
            "detail": support_detail,
            "method_sketch_width": sketch_width,
            "expected_actual_width": known_width,
        },
        "attempts": [],
    }


def read_record(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def git_head() -> str:
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()


def known_pushed_sha(sha: str) -> bool:
    """Check that a run's checkpoint is logged and remains in local history."""
    lines = LOG_PATH.read_text(encoding="utf-8-sig").splitlines()
    logged = any(
        f"pushed_sha={sha}" in line
        and " GIT_CHECKPOINT " in line
        and "remote_verified=true" in line
        for line in lines
    )
    if not logged:
        return False
    try:
        subprocess.check_call(
            ["git", "merge-base", "--is-ancestor", sha, "HEAD"],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return True
    except subprocess.CalledProcessError:
        return False


def verify_execution_checkpoint(pushed_sha: str) -> None:
    branch = subprocess.check_output(
        ["git", "branch", "--show-current"], cwd=ROOT, text=True
    ).strip()
    if branch != "main":
        raise RuntimeError(
            f"expected remote default branch main, found {branch}"
        )
    remote_info = subprocess.check_output(
        ["git", "ls-remote", "--symref", "origin", "HEAD"], cwd=ROOT, text=True
    )
    remote_head = subprocess.check_output(
        ["git", "ls-remote", "origin", "refs/heads/main"], cwd=ROOT, text=True
    ).split()[0]
    if "ref: refs/heads/main" not in remote_info or remote_head != pushed_sha:
        raise RuntimeError(
            "live remote default branch SHA differs from pushed_sha"
        )
    if git_head() != pushed_sha:
        raise RuntimeError(
            "HEAD differs from the most recent verified pushed_sha"
        )
    lines = LOG_PATH.read_text(encoding="utf-8-sig").splitlines()
    checkpoint = next(
        (line for line in reversed(lines) if " GIT_CHECKPOINT " in line), None
    )
    if checkpoint is None or f"pushed_sha={pushed_sha}" not in checkpoint:
        raise RuntimeError("progress.log has no matching GIT_CHECKPOINT")
    if (
        "remote_verified=true" not in checkpoint
        or "dirty=false" not in checkpoint
    ):
        raise RuntimeError(
            "latest checkpoint is not remotely verified and clean"
        )
    status = subprocess.check_output(
        ["git", "status", "--porcelain=v1", "-z"], cwd=ROOT
    ).decode("utf-8", errors="replace")
    if status:
        paths = [item for item in status.split("\0") if item]
        out_of_scope = [
            item
            for item in paths
            if "experiments/sweep/" not in item.replace("\\", "/")
        ]
        if out_of_scope:
            raise RuntimeError(
                "unauthorized working-tree changes: " + ", ".join(out_of_scope)
            )


def _write_state(
    candidate: dict[str, Any],
    matrix: dict[str, Any],
    matrix_sha: str,
    pushed_sha: str,
    status: str,
    reason: str | None,
    skip_code: str | None = None,
    eta: str | None = None,
) -> dict[str, Any]:
    record = candidate_record(
        candidate,
        matrix,
        matrix_sha,
        pushed_sha,
        status,
        reason,
        skip_code,
        eta,
    )
    atomic_json(RUNS_DIR / f"{candidate['run_id']}.json", record)
    return record


def initialize_ledger(
    candidates: list[dict[str, Any]],
    matrix: dict[str, Any],
    matrix_sha: str,
    pushed_sha: str,
) -> None:
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    for candidate in candidates:
        path = RUNS_DIR / f"{candidate['run_id']}.json"
        if path.exists():
            record = read_record(path)
            if record.get("run_id") != candidate["run_id"]:
                raise RuntimeError(f"run identity mismatch in {path.name}")
            if record.get("matrix_sha") != matrix_sha:
                raise RuntimeError(
                    f"matrix hash mismatch in {path.name}; refusing overwrite"
                )
            old_pushed_sha = str(record.get("pushed_sha") or "")
            if old_pushed_sha != pushed_sha and not known_pushed_sha(
                old_pushed_sha
            ):
                raise RuntimeError(
                    f"unverified old pushed SHA in {path.name}; refusing overwrite"
                )
            if (
                old_pushed_sha != pushed_sha
                and record.get("status") == "PENDING"
            ):
                record["pushed_sha"] = pushed_sha
                atomic_json(path, record)
                reason = str(
                    record.get("reason")
                    or "queued for execution under the latest pushed checkpoint"
                )
                eta = record.get("eta")
                eta_text = (
                    str(eta)
                    if eta
                    else "unavailable(no-measured-pilot-throughput)"
                )
                append_log(
                    f"PENDING M={record['order']} H={record['width']} N={record['binding_count']} "
                    f"method={record['method']} seed={record['seed_id']} reason={json.dumps(reason)} "
                    f"ETA={eta_text} run_id={record['run_id']} phase={record['experiment_phase']} "
                    f"pushed_sha={pushed_sha}"
                )
            continue
        skip_code, reason, _ = method_support(candidate, matrix)
        if skip_code:
            _write_state(
                candidate,
                matrix,
                matrix_sha,
                pushed_sha,
                "SKIPPED",
                reason,
                skip_code,
            )
            append_log(
                f"SKIP M={candidate['order']} H={candidate['width']} N={candidate['binding_count']} "
                f"method={candidate['method']} seed={candidate['seed_id']} reason={skip_code} "
                f"detail={json.dumps(reason, ensure_ascii=False)} run_id={candidate['run_id']} "
                f"phase={candidate['experiment_phase']}"
            )
        else:
            reason = "queued; waiting for measured Order–Width pilot throughput before a credible ETA can be set"
            _write_state(
                candidate, matrix, matrix_sha, pushed_sha, "PENDING", reason
            )
            append_log(
                f"PENDING M={candidate['order']} H={candidate['width']} N={candidate['binding_count']} "
                f"method={candidate['method']} seed={candidate['seed_id']} reason={json.dumps(reason)} "
                "ETA=unavailable(no-measured-pilot-throughput) "
                f"run_id={candidate['run_id']} phase={candidate['experiment_phase']}"
            )


def _tensor_bytes(value: Any) -> int:
    """Count tensor storage recursively in a recurrent state object."""
    if isinstance(value, torch.Tensor):
        return value.numel() * value.element_size()
    if isinstance(value, (tuple, list)):
        return sum(_tensor_bytes(item) for item in value)
    if isinstance(value, dict):
        return sum(_tensor_bytes(item) for item in value.values())
    if hasattr(value, "__dict__"):
        return sum(_tensor_bytes(item) for item in vars(value).values())
    return 0


class WorkingSetSampler:
    """Sample current process working set during one run."""

    class _Counters(ctypes.Structure):
        _fields_ = [
            ("cb", ctypes.c_ulong),
            ("PageFaultCount", ctypes.c_ulong),
            ("PeakWorkingSetSize", ctypes.c_size_t),
            ("WorkingSetSize", ctypes.c_size_t),
            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
            ("PagefileUsage", ctypes.c_size_t),
            ("PeakPagefileUsage", ctypes.c_size_t),
        ]

    def __init__(self) -> None:
        self.peak: int | None = None
        self.error: str | None = None
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def _sample(self) -> int:
        if sys.platform != "win32":
            raise OSError("working-set sampler is implemented for Windows")
        from ctypes import wintypes

        counters = self._Counters()
        counters.cb = ctypes.sizeof(self._Counters)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        psapi = ctypes.WinDLL("psapi", use_last_error=True)
        get_current_process = kernel32.GetCurrentProcess
        get_current_process.argtypes = []
        get_current_process.restype = wintypes.HANDLE
        get_process_memory_info = psapi.GetProcessMemoryInfo
        get_process_memory_info.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(self._Counters),
            wintypes.DWORD,
        ]
        get_process_memory_info.restype = wintypes.BOOL
        handle = get_current_process()
        ok = get_process_memory_info(
            handle, ctypes.byref(counters), counters.cb
        )
        if not ok:
            raise ctypes.WinError(ctypes.get_last_error())
        return int(counters.WorkingSetSize)

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                current = self._sample()
                self.peak = (
                    current if self.peak is None else max(self.peak, current)
                )
            except Exception as exc:
                self.error = f"{type(exc).__name__}: {exc}"
                return
            self._stop.wait(0.05)

    def start(self) -> None:
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def close(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=1)


def environment_record() -> dict[str, Any]:
    """Capture actual software and hardware metadata."""
    try:
        from experiments.synthetic.sequence_order import _hardware_metadata

        hardware = _hardware_metadata()
    except Exception as exc:
        hardware = {"measurement_error": f"{type(exc).__name__}: {exc}"}
    return {
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": hardware,
        "torch_num_threads": torch.get_num_threads(),
        "dtype": "torch.float32",
        "byteorder": sys.byteorder,
    }


def mapping_digest(mappings: tuple[tuple[int, ...], ...]) -> str:
    """Hash a split's canonical mapping assignments."""
    canonical = json.dumps(sorted(mappings), separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def make_embedding(vocabulary_size: int, input_dim: int) -> nn.Embedding:
    """Build the source task's fixed one-hot token embedding."""
    embedding = nn.Embedding(vocabulary_size, input_dim, padding_idx=0)
    weights = torch.zeros(vocabulary_size, input_dim, dtype=torch.float32)
    weights[1:, 1:] = torch.eye(vocabulary_size - 1, dtype=torch.float32)
    with torch.no_grad():
        embedding.weight.copy_(weights)
    embedding.weight.requires_grad_(False)
    return embedding


def extract_features(
    core: nn.Module,
    embedding: nn.Embedding,
    tokens: torch.Tensor,
    batch_size: int,
    projection: torch.Tensor | None,
) -> tuple[torch.Tensor, Any]:
    """Extract final features in the audited bounded batch size."""
    batches: list[torch.Tensor] = []
    final_state: Any = None
    with torch.no_grad():
        for start in range(0, tokens.shape[0], batch_size):
            increments = embedding(tokens[start : start + batch_size])
            prefixes, final_state = core(increments)
            features = prefixes[:, -1].detach()
            if projection is not None:
                features = features @ projection
            batches.append(features)
    return torch.cat(batches, dim=0), final_state


def build_core(
    candidate: dict[str, Any],
    matrix: dict[str, Any],
    projection_seed: int | None,
    sketch_width: int | None,
) -> tuple[nn.Module, torch.Tensor | None, dict[str, Any]]:
    """Construct an audited feature core and optional Gaussian projection."""
    input_dim = int(matrix["audited_existing_task"]["input_dim"])
    order = int(candidate["order"])
    raw_dim = raw_feature_dim(input_dim, order)
    method = candidate["method"]
    if method in {"exact", "gaussian"}:
        core: nn.Module = TruncatedSignatureCore(input_dim, order)
        if method == "exact":
            return (
                core,
                None,
                {
                    "implementation": "kskbl.core.TruncatedSignatureCore",
                    "feature_size": int(core.feature_size),
                    "projection_seed": None,
                },
            )
        if projection_seed is None:
            raise ValueError("Gaussian projection seed is missing")
        generator = torch.Generator(device="cpu").manual_seed(projection_seed)
        projection = torch.randn(
            raw_dim, int(candidate["width"]), generator=generator
        ) / math.sqrt(raw_dim)
        projection_hash = hashlib.sha256(
            bytes(projection.contiguous().view(torch.uint8).untyped_storage())
        ).hexdigest()
        return (
            core,
            projection,
            {
                "implementation": "Gaussian projection adapter following registered_ablations.py",
                "projection_shape": [raw_dim, int(candidate["width"])],
                "projection_scale": f"1/sqrt({raw_dim})",
                "projection_seed": projection_seed,
                "projection_sha256": projection_hash,
            },
        )
    if method == "ts":
        if projection_seed is None or sketch_width is None:
            raise ValueError("TS seed or sketch width is missing")
        core = SelectiveTensorSketchCore(
            input_dim, sketch_width, projection_seed
        )
        buffer_bytes = b"".join(
            bytes(buf.detach().contiguous().view(torch.uint8).untyped_storage())
            for buf in core.buffers()
        )
        return (
            core,
            None,
            {
                "implementation": "kskbl.logsignature.SelectiveTensorSketchCore",
                "implementation_difference": "exact Lie second level and TensorSketch of the symmetric endpoint term",
                "sketch_dim": sketch_width,
                "fixed_buffers_sha256": hashlib.sha256(
                    buffer_bytes
                ).hexdigest(),
            },
        )
    if method == "recursive_ts":
        if projection_seed is None or sketch_width is None:
            raise ValueError("recursive TS seed or sketch width is missing")
        core = RecursiveSignature3TensorSketch(
            input_dim, sketch_width, projection_seed
        )
        buffer_bytes = b"".join(
            bytes(buf.detach().contiguous().view(torch.uint8).untyped_storage())
            for buf in core.buffers()
        )
        return (
            core,
            None,
            {
                "implementation": "experiments.synthetic.recursive_signature3_tensorsketch.RecursiveSignature3TensorSketch",
                "implementation_difference": "exact levels zero through two and recursively updated TensorSketch of the full third tensor level",
                "sketch_dim": sketch_width,
                "fixed_buffers_sha256": hashlib.sha256(
                    buffer_bytes
                ).hexdigest(),
            },
        )
    raise ValueError(f"unsupported method {method}")


def evaluate(
    classifier: nn.Linear, features: torch.Tensor, labels: torch.Tensor
) -> tuple[float, int]:
    """Evaluate the readout and return accuracy plus exact correct count."""
    classifier.eval()
    with torch.inference_mode():
        logits = classifier(features)
        correct = int((logits.argmax(dim=-1) == labels).sum().item())
    return correct / int(labels.numel()), correct


def execute_candidate(
    candidate: dict[str, Any],
    matrix: dict[str, Any],
    matrix_sha: str,
    pushed_sha: str,
    record: dict[str, Any],
) -> dict[str, Any]:
    """Run one eligible candidate; preserve a complete record on failure."""
    task = matrix["audited_existing_task"]
    training = task["training"]
    skip_code, _, sketch_width = method_support(candidate, matrix)
    if skip_code:
        raise ValueError(
            "internal error: unsupported candidate reached execution"
        )
    seeds = seed_values(candidate, matrix, sketch_width)
    data_seed = int(seeds["data_seed"])
    init_seed = int(seeds["initialization_seed"])
    projection_seed = seeds["projection_seed"]
    started_at = utc_now()
    start_time = time.perf_counter()
    stage = "dataset"
    timings: dict[str, float | None] = {
        "feature_extraction_seconds": None,
        "training_seconds": None,
        "evaluation_seconds": None,
    }
    sampler = WorkingSetSampler()
    sampler.start()
    attempt = len(record.get("attempts", [])) + 1
    record.update(
        {
            "status": "PENDING",
            "reason": "execution attempt started",
            "eta": None,
            "started_at": started_at,
            "finished_at": None,
        }
    )
    record.setdefault("attempts", []).append(
        {"attempt": attempt, "started_at": started_at, "status": "RUNNING"}
    )
    atomic_json(RUNS_DIR / f"{candidate['run_id']}.json", record)
    append_log(
        f"START run_id={candidate['run_id']} phase={candidate['experiment_phase']} "
        f"attempt={attempt} pushed_sha={pushed_sha}"
    )
    try:
        train_split, test_split = make_dataset(data_seed)
        train_disjoint = not (
            set(train_split.mappings) & set(test_split.mappings)
        )
        if not train_disjoint:
            raise AssertionError("train and test mapping sets overlap")
        train_hash = mapping_digest(train_split.mappings)
        test_hash = mapping_digest(test_split.mappings)
        if len(train_split.mappings) != int(task["train_mapping_count"]):
            raise AssertionError("source train mapping count changed")
        if len(test_split.mappings) != int(task["test_mapping_count"]):
            raise AssertionError("source test mapping count changed")

        stage = "feature_extraction"
        feature_start = time.perf_counter()
        core, projection, method_details = build_core(
            candidate, matrix, projection_seed, sketch_width
        )
        embedding = make_embedding(
            int(task["vocabulary_size"]), int(task["input_dim"])
        )
        feature_batch = int(training["feature_extraction_batch_size"])
        train_features, _ = extract_features(
            core, embedding, train_split.tokens, feature_batch, projection
        )
        test_features, final_state = extract_features(
            core, embedding, test_split.tokens, feature_batch, projection
        )
        actual_width = int(train_features.shape[-1])
        if actual_width != int(candidate["width"]):
            raise AssertionError(
                f"actual width {actual_width} differs from H={candidate['width']}"
            )
        state_batch = (
            int(test_split.tokens.shape[0] % feature_batch) or feature_batch
        )
        state_size = _tensor_bytes(final_state) // state_batch
        feature_seconds = time.perf_counter() - feature_start
        timings["feature_extraction_seconds"] = feature_seconds

        stage = "training"
        classifier = nn.Linear(actual_width, len(task["value_ids"]))
        torch.manual_seed(init_seed)
        nn.init.xavier_uniform_(classifier.weight)
        nn.init.zeros_(classifier.bias)
        optimizer = torch.optim.Adam(
            classifier.parameters(), lr=float(training["learning_rate"])
        )
        loss_function = nn.CrossEntropyLoss()
        train_start = time.perf_counter()
        classifier.train()
        for _ in range(int(training["epochs"])):
            optimizer.zero_grad(set_to_none=True)
            loss = loss_function(classifier(train_features), train_split.labels)
            loss.backward()
            optimizer.step()
        training_seconds = time.perf_counter() - train_start
        timings["training_seconds"] = training_seconds

        stage = "evaluation"
        eval_start = time.perf_counter()
        train_accuracy, _ = evaluate(
            classifier, train_features, train_split.labels
        )
        test_accuracy, test_correct = evaluate(
            classifier, test_features, test_split.labels
        )
        evaluation_seconds = time.perf_counter() - eval_start
        timings["evaluation_seconds"] = evaluation_seconds
        parameters = list(embedding.parameters()) + list(
            classifier.parameters()
        )
        parameter_count = sum(parameter.numel() for parameter in parameters)
        runtime_seconds = time.perf_counter() - start_time
        sampler.close()
        finished_at = utc_now()
        record["attempts"][-1].update(
            {
                "finished_at": finished_at,
                "status": "COMPLETED",
                "runtime_seconds": runtime_seconds,
            }
        )
        record.update(
            {
                "pushed_sha": pushed_sha,
                "actual_width": actual_width,
                "raw_feature_dim": raw_feature_dim(
                    int(task["input_dim"]), int(candidate["order"])
                ),
                "train_accuracy": train_accuracy,
                "validation_accuracy": None,
                "test_accuracy": test_accuracy,
                "train_sample_count": int(train_split.tokens.shape[0]),
                "validation_sample_count": None,
                "test_sample_count": int(test_split.tokens.shape[0]),
                "test_correct_count": test_correct,
                "chance_accuracy": float(task["chance_accuracy"]),
                "parameter_count": int(parameter_count),
                "state_size_bytes": int(state_size),
                "feature_extraction_seconds": feature_seconds,
                "training_seconds": training_seconds,
                "evaluation_seconds": evaluation_seconds,
                "runtime_seconds": runtime_seconds,
                "peak_memory_bytes": sampler.peak,
                "device": "cpu",
                "environment": environment_record(),
                "status": "COMPLETED",
                "reason": None,
                "skip_code": None,
                "started_at": started_at,
                "finished_at": finished_at,
                "error_details": None,
                "eta": None,
                "missing_metric_reasons": {
                    "validation_accuracy": task["validation_policy"],
                    "validation_sample_count": task["validation_policy"],
                    "peak_memory_bytes": (
                        sampler.error
                        or "working-set sampler returned no sample"
                    )
                    if sampler.peak is None
                    else None,
                },
                "dataset_config": {
                    **record["dataset_config"],
                    "train_mapping_hash": train_hash,
                    "test_mapping_hash": test_hash,
                    "train_test_mapping_disjoint": train_disjoint,
                    "mapping_count_observed": {
                        "train": len(train_split.mappings),
                        "test": len(test_split.mappings),
                    },
                },
                "training_config": {
                    **record["training_config"],
                    "test_data_used_for_training": False,
                    "actual_readout_width": actual_width,
                    "only_linear_readout_trainable": True,
                    "readout_initialization_seed": init_seed,
                    "feature_extraction_batch_size": feature_batch,
                },
                "method_details": method_details,
            }
        )
        atomic_json(RUNS_DIR / f"{candidate['run_id']}.json", record)
        append_log(
            f"COMPLETED run_id={candidate['run_id']} test_accuracy={test_accuracy:.12g} "
            f"runtime_seconds={runtime_seconds:.6f}"
        )
        del (
            train_features,
            test_features,
            projection,
            core,
            embedding,
            classifier,
        )
        return record
    except Exception as exc:
        sampler.close()
        finished_at = utc_now()
        runtime_seconds = time.perf_counter() - start_time
        record["attempts"][-1].update(
            {
                "finished_at": finished_at,
                "status": "FAILED",
                "runtime_seconds": runtime_seconds,
            }
        )
        record.update(
            {
                "status": "FAILED",
                "reason": f"{type(exc).__name__}: {exc}",
                "started_at": started_at,
                "finished_at": finished_at,
                "runtime_seconds": runtime_seconds,
                "peak_memory_bytes": sampler.peak,
                "device": "cpu",
                "environment": environment_record(),
                "feature_extraction_seconds": timings[
                    "feature_extraction_seconds"
                ],
                "training_seconds": timings["training_seconds"],
                "evaluation_seconds": timings["evaluation_seconds"],
                "error_details": {
                    "type": type(exc).__name__,
                    "message": str(exc),
                    "traceback": traceback.format_exc(),
                    "failed_phase": stage,
                    "failed_at": finished_at,
                    "resources_at_failure": {
                        "runtime_seconds": runtime_seconds,
                        "peak_memory_bytes": sampler.peak,
                        "peak_memory_error": sampler.error,
                        **timings,
                        "device": "cpu",
                    },
                },
            }
        )
        atomic_json(RUNS_DIR / f"{candidate['run_id']}.json", record)
        append_log(
            f"FAILED run_id={candidate['run_id']} reason={type(exc).__name__} phase={stage} "
            f"runtime_seconds={runtime_seconds:.6f}"
        )
        return record


def read_all_records() -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    if RUNS_DIR.exists():
        for path in sorted(RUNS_DIR.glob("*.json")):
            record = read_record(path)
            records[str(record["run_id"])] = record
    return records


def update_confirmatory_etas(candidates: list[dict[str, Any]]) -> None:
    """Estimate remaining confirmatory ETAs from matched pilot measurements."""
    records = read_all_records()
    durations: dict[tuple[Any, ...], list[float]] = {}
    keys = ("method", "order", "width", "binding_count")
    for candidate in candidates:
        if candidate["experiment_phase"] != "pilot":
            continue
        record = records.get(candidate["run_id"])
        if record and record.get("status") == "COMPLETED":
            key = tuple(candidate[name] for name in keys)
            durations.setdefault(key, []).append(
                float(record["runtime_seconds"])
            )
    now = datetime.now(timezone.utc)
    queue_seconds = 0.0
    changed = 0
    for candidate in candidates:
        if candidate["experiment_phase"] != "confirmatory":
            continue
        record = records.get(candidate["run_id"])
        if not record or record.get("status") != "PENDING":
            continue
        key = tuple(candidate[name] for name in keys)
        samples = durations.get(key, [])
        if not samples:
            continue
        estimate = sorted(samples)[len(samples) // 2]
        queue_seconds += estimate
        eta = (
            (now + timedelta(seconds=queue_seconds))
            .replace(microsecond=0)
            .isoformat()
            .replace("+00:00", "Z")
        )
        reason = f"queued confirmatory run; ETA uses median runtime from {len(samples)} matched completed pilot run(s)"
        record.update({"eta": eta, "reason": reason})
        atomic_json(RUNS_DIR / f"{candidate['run_id']}.json", record)
        append_log(
            f"PENDING M={candidate['order']} H={candidate['width']} N={candidate['binding_count']} "
            f"method={candidate['method']} seed={candidate['seed_id']} reason={json.dumps(reason)} "
            f"ETA={eta} run_id={candidate['run_id']} phase=confirmatory"
        )
        changed += 1
    if changed:
        append_log(
            f"AUDIT confirmatory_eta_updates={changed} based_on=matched_pilot_runtime"
        )


def _available_memory_bytes() -> int | None:
    if sys.platform != "win32":
        return None

    class MemoryStatus(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    value = MemoryStatus()
    value.dwLength = ctypes.sizeof(MemoryStatus)
    if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(value)):
        return int(value.ullAvailPhys)
    return None


def preflight(
    candidates: list[dict[str, Any]], matrix: dict[str, Any]
) -> dict[str, Any]:
    """Estimate temporary memory and disk needs before the first run."""
    task = matrix["audited_existing_task"]
    batch = int(task["training"]["feature_extraction_batch_size"])
    sequence = int(task["sequence_length"])
    sample_count = int(task["train_sample_count"]) + int(
        task["test_sample_count"]
    )
    estimates = []
    for item in candidates:
        skip, _, sketch = method_support(item, matrix)
        if skip:
            continue
        raw = raw_feature_dim(int(task["input_dim"]), int(item["order"]))
        actual = (
            expected_actual_width(item, int(task["input_dim"]), sketch) or 0
        )
        projection = (
            raw * int(item["width"]) * 4 if item["method"] == "gaussian" else 0
        )
        activation = batch * sequence * max(raw, actual) * 4
        stored_features = sample_count * actual * 4
        estimates.append(
            projection + activation + stored_features + 256 * 1024 * 1024
        )
    return {
        "eligible_candidates": len(estimates),
        "estimated_peak_bytes_including_256MiB_overhead": max(
            estimates, default=0
        ),
        "available_memory_bytes": _available_memory_bytes(),
        "free_disk_bytes": int(shutil.disk_usage(SWEEP).free),
        "estimated_run_json_budget_bytes": len(candidates) * 16384,
        "runtime_eta": "not estimable until an Order–Width pilot run is measured",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase", choices=("pilot", "confirmatory", "all"), default="all"
    )
    parser.add_argument("--core-pilot", action="store_true")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    matrix, matrix_sha = load_matrix()
    candidates = expand_matrix(matrix)
    expected = int(matrix["plan_counts"]["total"])
    if len(candidates) != expected:
        raise RuntimeError(
            f"matrix expanded to {len(candidates)}, expected {expected}"
        )
    pushed_sha = git_head()
    verify_execution_checkpoint(pushed_sha)
    torch.set_num_threads(
        int(matrix["audited_existing_task"]["training"]["torch_num_threads"])
    )
    initialize_ledger(candidates, matrix, matrix_sha, pushed_sha)
    log_contents = LOG_PATH.read_text(encoding="utf-8-sig")
    if "AUDIT preflight " not in log_contents:
        report = preflight(candidates, matrix)
        append_log(
            "AUDIT preflight "
            + " ".join(f"{key}={value}" for key, value in report.items())
        )
    if args.phase in ("confirmatory", "all"):
        # Recalculate queued ETAs at the actual start/resume time. Pilot
        # audits and checkpointing can take long enough to make an earlier
        # queue estimate stale before confirmatory execution begins.
        update_confirmatory_etas(candidates)

    selected: list[dict[str, Any]] = []
    for item in candidates:
        if args.core_pilot:
            include = (
                item["experiment_phase"] == "pilot"
                and item["binding_count"] == 4
                and item["seed_id"] in (0, 1, 2)
                and item["order"] in (2, 3)
                and item["method"]
                in ("exact", "gaussian", "ts", "recursive_ts")
            )
        elif args.phase == "all":
            include = True
        else:
            include = item["experiment_phase"] == args.phase
        if not include:
            continue
        record = read_record(RUNS_DIR / f"{item['run_id']}.json")
        if record["status"] in {"SKIPPED", "FAILED"}:
            continue
        if record["status"] == "COMPLETED":
            if record.get("matrix_sha") != matrix_sha or not known_pushed_sha(
                str(record.get("pushed_sha") or "")
            ):
                raise RuntimeError(
                    f"completed duplicate is not verifiable: {item['run_id']}"
                )
            append_log(
                f"SKIP M={item['order']} H={item['width']} N={item['binding_count']} "
                f"method={item['method']} seed={item['seed_id']} reason=DUPLICATE_VERIFIED "
                f"run_id={item['run_id']}"
            )
            continue
        selected.append(item)

    counts_before = {
        name: 0 for name in ("COMPLETED", "SKIPPED", "FAILED", "PENDING")
    }
    for record in read_all_records().values():
        counts_before[str(record["status"])] += 1
    append_log(
        f"AUDIT selected_runs={len(selected)} mode={'core_pilot' if args.core_pilot else args.phase} "
        f"matrix_sha={matrix_sha} pushed_sha={pushed_sha} completed_before={counts_before['COMPLETED']}"
    )
    for item in selected:
        run_id = str(item["run_id"])
        lock_path = RUNS_DIR / f"{run_id}.lock"
        try:
            descriptor = os.open(
                lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY
            )
        except FileExistsError:
            path = RUNS_DIR / f"{run_id}.json"
            record = read_record(path)
            reason = "another executor holds this run_id lock; owner cannot be verified"
            record.update({"status": "PENDING", "reason": reason, "eta": None})
            atomic_json(path, record)
            append_log(
                f"PENDING M={item['order']} H={item['width']} N={item['binding_count']} "
                f"method={item['method']} seed={item['seed_id']} reason={json.dumps(reason)} "
                f"ETA=unavailable(run_lock_owner_not_verified) run_id={run_id}"
            )
            continue
        os.write(descriptor, f"pid={os.getpid()}\n".encode("ascii"))
        os.close(descriptor)
        try:
            record = read_record(RUNS_DIR / f"{run_id}.json")
            if any(
                attempt.get("status") == "RUNNING"
                for attempt in record.get("attempts", [])
            ):
                append_log(
                    f"RESUME run_id={run_id} reason=prior_attempt_has_no_terminal_record"
                )
            execute_candidate(item, matrix, matrix_sha, pushed_sha, record)
        finally:
            try:
                lock_path.unlink()
            except FileNotFoundError:
                pass
    if not args.core_pilot and args.phase in ("pilot", "all"):
        update_confirmatory_etas(candidates)
    records = read_all_records()
    counts = {name: 0 for name in ("COMPLETED", "SKIPPED", "FAILED", "PENDING")}
    for item in candidates:
        record = records.get(item["run_id"])
        counts[str(record["status"]) if record else "PENDING"] += 1
    append_log(
        "AUDIT phase_summary "
        + " ".join(f"{key.lower()}={value}" for key, value in counts.items())
    )
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
