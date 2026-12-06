"""Measure scoped resources at a preregistered equal-quality target."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import random
import statistics
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.attributed_baseline_comparison import (
    _process_working_set_bytes,
)
from experiments.synthetic.phase8_comparative_evaluation import (
    GRUSequenceClassifier,
)
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from experiments.synthetic.variable_length_order import (
    MAX_SEQUENCE_LENGTH,
    MIN_SEQUENCE_LENGTH,
    SequenceSplit,
    _make_split,
)
from kskbl import KSKBLConfig, KSKBLSequenceClassifier

SEEDS = (20261251, 20261252, 20261253)
TRAIN_PAIR_COUNT = 1024
VALIDATION_PAIR_COUNT = 512
TEST_PAIR_COUNT = 512
UPDATES = 201
LEARNING_RATE = 0.03
QUALITY_TARGET = 0.95
TEST_MEAN_DIFFERENCE_TOLERANCE = 0.025
LATENCY_BATCH_SIZE = 128
LATENCY_WARMUPS = 5
LATENCY_REPEATS = 31
T_975_DF2 = 4.302652729911275


def _git_commit() -> str | None:
    """Return the active Git commit, if this is a Git checkout."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _source_hashes() -> dict[str, str]:
    """Hash all project sources and the frozen protocol used by this run."""
    root = Path(__file__).resolve().parents[2]
    paths = (
        "experiments/synthetic/equal_quality_comparison.py",
        "experiments/synthetic/attributed_baseline_comparison.py",
        "experiments/synthetic/phase8_comparative_evaluation.py",
        "experiments/synthetic/sequence_order.py",
        "experiments/synthetic/variable_length_order.py",
        "kskbl/config.py",
        "kskbl/core.py",
        "kskbl/model.py",
        "research/protocols/TG-P12_EQUAL_QUALITY.md",
    )
    return {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in paths
    }


def _make_splits(seed: int) -> dict[str, SequenceSplit]:
    """Create three pair-disjoint splits from a single deterministic stream."""
    rng = random.Random(seed)
    seen: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    return {
        "train": _make_split(rng, TRAIN_PAIR_COUNT, seen),
        "validation": _make_split(rng, VALIDATION_PAIR_COUNT, seen),
        "test": _make_split(rng, TEST_PAIR_COUNT, seen),
    }


def _split_payload(split: SequenceSplit) -> dict[str, object]:
    """Return canonical raw split arrays for hashing and archival."""
    return {
        "tokens": split.tokens.tolist(),
        "lengths": split.lengths.tolist(),
        "labels": split.labels.tolist(),
    }


def _split_hash(split: SequenceSplit) -> str:
    payload = json.dumps(
        _split_payload(split),
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _new_model(name: str, seed: int) -> nn.Module:
    """Build one fixed configuration with deterministic per-model weights."""
    if name == "signature":
        torch.manual_seed(seed)
        return KSKBLSequenceClassifier(
            KSKBLConfig(
                vocab_size=5,
                embedding_dim=3,
                signature_depth=2,
                num_classes=2,
                padding_idx=0,
                append_clock=False,
            )
        )
    if name == "gru":
        torch.manual_seed(seed + 100000)
        return GRUSequenceClassifier()
    raise ValueError(f"unsupported condition: {name}")


def _evaluate(
    model: nn.Module,
    split: SequenceSplit,
) -> tuple[float, float]:
    """Evaluate cross-entropy and accuracy on one frozen split."""
    model.eval()
    with torch.inference_mode():
        logits = cast(torch.Tensor, model(split.tokens, split.lengths))
        loss = float(nn.functional.cross_entropy(logits, split.labels))
        accuracy = float((logits.argmax(dim=-1) == split.labels).float().mean())
    return loss, accuracy


def _working_set_sample() -> int:
    """Sample process RSS or fail rather than silently omit memory evidence."""
    sample = _process_working_set_bytes()
    if sample is None:
        raise RuntimeError("process working-set measurement is unavailable")
    return sample


def _measure_latency(model: nn.Module, split: SequenceSplit) -> list[float]:
    """Collect host wall-clock latency in milliseconds for fixed-size batches."""
    model.eval()
    tokens = split.tokens[:LATENCY_BATCH_SIZE]
    lengths = split.lengths[:LATENCY_BATCH_SIZE]
    with torch.inference_mode():
        for _ in range(LATENCY_WARMUPS):
            model(tokens, lengths)
        samples: list[float] = []
        for _ in range(LATENCY_REPEATS):
            started = time.perf_counter()
            model(tokens, lengths)
            samples.append((time.perf_counter() - started) * 1000.0)
    return samples


def _run_condition(
    model: nn.Module,
    splits: dict[str, SequenceSplit],
) -> dict[str, object]:
    """Train once and collect validation, test, runtime, and memory evidence."""
    train_split = splits["train"]
    working_set_start = _working_set_sample()
    working_set_samples = [working_set_start]
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_train_loss: float | None = None
    gradients_finite = True
    started = time.perf_counter()
    for update in range(UPDATES):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = cast(
            torch.Tensor,
            model(train_split.tokens, train_split.lengths),
        )
        loss = loss_function(logits, train_split.labels)
        if initial_train_loss is None:
            initial_train_loss = float(loss.detach())
        loss.backward()
        gradients_finite = gradients_finite and all(
            parameter.grad is None or bool(torch.isfinite(parameter.grad).all())
            for parameter in model.parameters()
        )
        if not gradients_finite:
            raise RuntimeError(f"non-finite gradient at update {update + 1}")
        optimizer.step()
        working_set_samples.append(_working_set_sample())
    training_seconds = time.perf_counter() - started

    train_loss, train_accuracy = _evaluate(model, train_split)
    validation_loss, validation_accuracy = _evaluate(
        model,
        splits["validation"],
    )
    test_loss, test_accuracy = _evaluate(model, splits["test"])
    latency_samples = _measure_latency(model, splits["test"])
    ordered_latency = sorted(latency_samples)
    p95_index = math.ceil(0.95 * len(ordered_latency)) - 1
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    parameter_bytes = sum(
        parameter.numel() * parameter.element_size()
        for parameter in model.parameters()
    )
    buffer_bytes = sum(
        buffer.numel() * buffer.element_size() for buffer in model.buffers()
    )
    return {
        "initial_train_loss": initial_train_loss,
        "final_train_loss": train_loss,
        "train_accuracy": train_accuracy,
        "validation_loss": validation_loss,
        "validation_accuracy": validation_accuracy,
        "test_loss": test_loss,
        "test_accuracy": test_accuracy,
        "optimizer_updates": UPDATES,
        "gradient_values_finite": gradients_finite,
        "parameter_count": parameter_count,
        "parameter_bytes": parameter_bytes,
        "buffer_bytes": buffer_bytes,
        "training_seconds": training_seconds,
        "inference_batch_size": LATENCY_BATCH_SIZE,
        "padded_length": int(splits["test"].tokens.shape[1]),
        "inference_latency_samples_ms": latency_samples,
        "inference_latency_median_ms": statistics.median(ordered_latency),
        "inference_latency_p95_ms": ordered_latency[p95_index],
        "process_working_set_start_bytes": working_set_start,
        "process_working_set_peak_sampled_bytes": max(working_set_samples),
        "process_working_set_samples_bytes": working_set_samples,
        "memory_measurement_scope": (
            "Process-wide sampled RSS; allocator retention and other prior "
            "conditions are included, not an isolated model peak."
        ),
    }


def _summary(values: list[float]) -> dict[str, float]:
    """Summarize three-seed values with dispersion and t interval."""
    mean = statistics.mean(values)
    sample_sd = statistics.stdev(values)
    half_width = T_975_DF2 * sample_sd / math.sqrt(len(values))
    return {
        "mean": mean,
        "population_standard_deviation": statistics.pstdev(values),
        "ci95_t_df2_lower": mean - half_width,
        "ci95_t_df2_upper": mean + half_width,
    }


def _condition_metrics(
    run: dict[str, object],
    name: str,
) -> dict[str, object]:
    """Return typed metrics for one condition in a per-seed record."""
    conditions = cast(dict[str, dict[str, object]], run["conditions"])
    return conditions[name]


def run_experiment(output_dir: Path) -> dict[str, object]:
    """Run the frozen equal-quality diagnostic and write raw input splits."""
    dirty_at_start = _working_tree_dirty()
    split_dir = output_dir.parent / "equal-quality-splits"
    split_dir.mkdir(parents=True, exist_ok=True)
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    runs: list[dict[str, object]] = []
    try:
        for seed_index, seed in enumerate(SEEDS):
            splits = _make_splits(seed)
            raw_payload = {
                name: _split_payload(split) for name, split in splits.items()
            }
            split_path = split_dir / f"seed-{seed}.json"
            split_path.write_text(
                json.dumps(raw_payload, indent=2) + "\n",
                encoding="utf-8",
            )
            split_hashes = {
                name: _split_hash(split) for name, split in splits.items()
            }
            condition_order = (
                ["signature", "gru"]
                if seed_index % 2 == 0
                else ["gru", "signature"]
            )
            models = {name: _new_model(name, seed) for name in condition_order}
            conditions = {
                name: _run_condition(model, splits)
                for name, model in models.items()
            }
            runs.append(
                {
                    "seed": seed,
                    "train_sequences": int(splits["train"].tokens.shape[0]),
                    "validation_sequences": int(
                        splits["validation"].tokens.shape[0]
                    ),
                    "test_sequences": int(splits["test"].tokens.shape[0]),
                    "split_sha256": split_hashes,
                    "raw_split_file": split_path.as_posix(),
                    "condition_order": condition_order,
                    "conditions": conditions,
                }
            )
    finally:
        torch.set_num_threads(previous_threads)

    names = ("signature", "gru")
    summaries: dict[str, dict[str, dict[str, float]]] = {}
    for name in names:
        condition_runs = [_condition_metrics(run, name) for run in runs]
        summaries[name] = {
            metric: _summary(
                [cast(float, item[metric]) for item in condition_runs]
            )
            for metric in (
                "validation_accuracy",
                "test_accuracy",
                "training_seconds",
                "inference_latency_median_ms",
                "inference_latency_p95_ms",
            )
        }
    signature_mean = summaries["signature"]["test_accuracy"]["mean"]
    gru_mean = summaries["gru"]["test_accuracy"]["mean"]
    validation_targets_met = all(
        cast(float, _condition_metrics(run, name)["validation_accuracy"])
        >= QUALITY_TARGET
        for run in runs
        for name in names
    )
    test_targets_met = all(
        summaries[name]["test_accuracy"]["mean"] >= QUALITY_TARGET
        for name in names
    )
    quality_difference = abs(signature_mean - gru_mean)
    matched_quality = (
        validation_targets_met
        and test_targets_met
        and quality_difference <= TEST_MEAN_DIFFERENCE_TOLERANCE
    )
    return {
        "test_id": "TG-P12",
        "status": "PASS" if matched_quality else "FAIL",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "branch": "main",
        "working_tree_dirty_at_start": dirty_at_start,
        "command": [
            ".\\.venv\\Scripts\\python.exe",
            "-m",
            "experiments.synthetic.equal_quality_comparison",
            "--output",
            str(output_dir),
        ],
        "source_sha256": _source_hashes(),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "cuda_available_in_pytorch": torch.cuda.is_available(),
        "torch_num_threads": 1,
        "random_seeds": list(SEEDS),
        "dataset": {
            "rule": "class 1 iff token 1 occurs before token 2",
            "minimum_length": MIN_SEQUENCE_LENGTH,
            "maximum_length": MAX_SEQUENCE_LENGTH,
            "train_reversal_pairs": TRAIN_PAIR_COUNT,
            "validation_reversal_pairs": VALIDATION_PAIR_COUNT,
            "test_reversal_pairs": TEST_PAIR_COUNT,
            "split_generation": "one Python random.Random stream per seed; shared disjoint reversal-pair set",
            "test_set_used_for_tuning": False,
        },
        "protocol": {
            "path": "research/protocols/TG-P12_EQUAL_QUALITY.md",
            "quality_target_validation_and_test_mean": QUALITY_TARGET,
            "test_mean_difference_tolerance": TEST_MEAN_DIFFERENCE_TOLERANCE,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch_updates": UPDATES,
            "latency_warmups": LATENCY_WARMUPS,
            "latency_repeats": LATENCY_REPEATS,
            "latency_scope": "Host wall-clock CPU time.",
            "condition_order_alternates": True,
            "hyperparameter_search": False,
        },
        "model_configurations": {
            "signature": {
                "architecture": "KSKBLSequenceClassifier",
                "embedding_dim": 3,
                "signature_depth": 2,
                "append_clock": False,
            },
            "gru": {
                "architecture": "GRUSequenceClassifier",
                "embedding_dim": 2,
                "hidden_dim": 2,
            },
        },
        "validation_targets_met_all_seed_conditions": validation_targets_met,
        "test_mean_targets_met": test_targets_met,
        "absolute_test_mean_accuracy_difference": quality_difference,
        "matched_quality": matched_quality,
        "summary": summaries,
        "runs": runs,
        "interpretation": (
            "PASS denotes the preregistered fixed quality target and resource "
            "comparison completed. It does not support a general efficiency "
            "ranking. Process RSS is process-wide; parameter counts differ."
        ),
    }


def main() -> None:
    """Parse arguments, run the comparison, and persist its record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/test_gaps/equal_quality.json"),
    )
    args = parser.parse_args()
    result = run_experiment(args.output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
