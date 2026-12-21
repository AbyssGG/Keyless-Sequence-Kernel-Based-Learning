"""Run preregistered synthetic learning diagnostics for TG-L03--L06."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy
import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence

from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from kskbl import KSKBLConfig, KSKBLSequenceClassifier

SEEDS = (20261231, 20261232, 20261233)
TRAIN_COUNT = 96
VALIDATION_COUNT = 48
TEST_COUNT = 96
EPOCHS = 40
BATCH_SIZE = 64
SIGNATURE_LR = 0.03
GRU_LR = 0.01
VOCAB_SIZE = 16
HELD_OUT_STATE_ORDER = (3, 2)
TRAIN_BUCKETS = {
    "TG-L03": ("delay_2", "delay_8"),
    "TG-L04": ("distance_8", "distance_32"),
    "TG-L05": ("length_8_seen", "length_16_seen"),
    "TG-L06": tuple(
        f"load{load}_distance{distance}"
        for load in (2, 4)
        for distance in (4, 16)
    ),
}
TEST_BUCKETS = {
    "TG-L03": ("delay_2", "delay_8", "delay_32"),
    "TG-L04": ("distance_8", "distance_32", "distance_128"),
    "TG-L05": tuple(
        f"length_{length}_{order}"
        for length in (8, 16, 32)
        for order in ("seen", "heldout")
    ),
    "TG-L06": tuple(
        f"load{load}_distance{distance}"
        for load in (2, 4, 8)
        for distance in (4, 16, 64)
    ),
}


@dataclass(frozen=True)
class Example:
    """One generated input, binary label, evaluation bucket, and controls."""

    tokens: tuple[int, ...]
    label: int
    condition: str
    bucket: str
    controls: dict[str, int]


class GRUControl(nn.Module):
    """A compact recurrent sequence-classification control."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(VOCAB_SIZE, 4, padding_idx=0)
        self.gru = nn.GRU(4, 16, batch_first=True)
        self.classifier = nn.Linear(16, 2)

    def forward(
        self, tokens: torch.Tensor, lengths: torch.Tensor
    ) -> torch.Tensor:
        embedded = self.embedding(tokens)
        packed = pack_padded_sequence(
            embedded,
            lengths.cpu(),
            batch_first=True,
            enforce_sorted=False,
        )
        _, hidden = self.gru(packed)
        return self.classifier(hidden[-1])


def _parse_condition(task_id: str, condition: str) -> tuple[int, ...]:
    """Return numeric generator parameters encoded by a frozen bucket."""
    if task_id == "TG-L03":
        return (int(condition.split("_")[1]),)
    if task_id == "TG-L04":
        return (int(condition.split("_")[1]),)
    if task_id == "TG-L05":
        return (int(condition.split("_")[1]),)
    parts = condition.split("_")
    return (int(parts[0][4:]), int(parts[1][8:]))


def _state_condition(condition: str) -> tuple[int, str]:
    """Return sequence length and frozen event-order split label."""
    parts = condition.split("_")
    if len(parts) != 3 or parts[0] != "length":
        raise ValueError(f"invalid TG-L05 condition: {condition}")
    if parts[2] not in ("seen", "heldout"):
        raise ValueError(f"invalid TG-L05 order split: {condition}")
    return int(parts[1]), parts[2]


def _baseline_controls(
    task_id: str, tokens: tuple[int, ...], load: int = 0
) -> dict[str, int]:
    """Compute simple references from input tokens without reading labels."""
    if task_id in ("TG-L03", "TG-L06"):
        pair_tokens = tokens[: 2 * load]
        pairs = [
            (pair_tokens[index], pair_tokens[index + 1])
            for index in range(0, len(pair_tokens), 2)
        ]
        query_position = tokens.index(11) + 1
        query_key = tokens[query_position]
        lookup = {key: value - 9 for key, value in pairs}
        values = [value - 9 for _, value in pairs]
        return {
            "count_frequency": int(sum(values) > len(values) / 2),
            "exact_key_value_lookup": lookup[query_key],
        }
    if task_id == "TG-L04":
        return {"first_cue": tokens[0] - 1, "majority_zero": 0}

    state = 0
    for event in tokens:
        if event == 1:
            state = 0
        elif event == 2:
            state = 1
        elif event == 3:
            state = 1 - state
        else:
            raise ValueError(f"unknown TG-L05 event token: {event}")
    return {"finite_state_reference": state, "majority_zero": 0}


def _recall_example(
    task_id: str,
    condition: str,
    rng: random.Random,
) -> Example:
    if task_id == "TG-L03":
        (delay,) = _parse_condition(task_id, condition)
        load = 4
    else:
        load, delay = _parse_condition(task_id, condition)

    keys = rng.sample(range(1, 9), load)
    assignments = {key: rng.choice((9, 10)) for key in keys}
    query_key = rng.choice(keys)
    pairs = list(assignments.items())
    rng.shuffle(pairs)
    pair_tokens = tuple(token for pair in pairs for token in pair)
    fillers = tuple(rng.choice((12, 13)) for _ in range(delay))
    if task_id == "TG-L03":
        tokens = pair_tokens + (11, query_key) + fillers + (14,)
        bucket = f"delay_{delay}"
    else:
        tokens = pair_tokens + fillers + (11, query_key, 14)
        bucket = f"load{load}_distance{delay}"

    label = assignments[query_key] - 9
    controls = _baseline_controls(task_id, tokens, load)
    return Example(tokens, label, condition, bucket, controls)


def _long_range_example(
    condition: str,
    rng: random.Random,
) -> Example:
    distance = int(condition.split("_")[1])
    cue = rng.choice((1, 2))
    distractors = tuple(rng.choice((3, 4, 5, 6)) for _ in range(distance))
    label = cue - 1
    return Example(
        (cue,) + distractors + (7,),
        label,
        condition,
        condition,
        _baseline_controls("TG-L04", (cue,) + distractors + (7,)),
    )


def _state_example(
    condition: str,
    rng: random.Random,
) -> Example:
    length, order_split = _state_condition(condition)
    while True:
        events = tuple(rng.choice((1, 2, 3)) for _ in range(length))
        has_heldout_order = any(
            events[index : index + 2] == HELD_OUT_STATE_ORDER
            for index in range(len(events) - 1)
        )
        if (order_split == "heldout") == has_heldout_order:
            break
    state = 0
    transitions = 0
    for event in events:
        previous = state
        if event == 1:
            state = 0
        elif event == 2:
            state = 1
        else:
            state = 1 - state
        transitions += int(state != previous)
    bucket = f"{condition}_changes_{transitions}"
    return Example(
        events,
        state,
        condition,
        bucket,
        _baseline_controls("TG-L05", events),
    )


def _make_example(
    task_id: str,
    condition: str,
    rng: random.Random,
) -> Example:
    if task_id in ("TG-L03", "TG-L06"):
        return _recall_example(task_id, condition, rng)
    if task_id == "TG-L04":
        return _long_range_example(condition, rng)
    return _state_example(condition, rng)


def _balanced_split(
    task_id: str,
    conditions: tuple[str, ...],
    count: int,
    seed: int,
    seen: set[tuple[int, ...]],
) -> list[Example]:
    examples: list[Example] = []
    for condition_index, condition in enumerate(conditions):
        rng = random.Random(seed + 1009 * condition_index)
        class_counts = [0, 0]
        target_per_class = count // 2
        while (
            len([item for item in examples if item.condition == condition])
            < count
        ):
            example = _make_example(task_id, condition, rng)
            if example.tokens in seen:
                continue
            if class_counts[example.label] >= target_per_class:
                continue
            seen.add(example.tokens)
            class_counts[example.label] += 1
            examples.append(example)
    return examples


def _make_task_splits(task_id: str, seed: int) -> dict[str, list[Example]]:
    """Build unique train/validation/test splits with frozen bucket counts."""
    seen: set[tuple[int, ...]] = set()
    return {
        "train": _balanced_split(
            task_id, TRAIN_BUCKETS[task_id], TRAIN_COUNT, seed + 11, seen
        ),
        "validation": _balanced_split(
            task_id,
            TRAIN_BUCKETS[task_id],
            VALIDATION_COUNT,
            seed + 23,
            seen,
        ),
        "test": _balanced_split(
            task_id, TEST_BUCKETS[task_id], TEST_COUNT, seed + 37, seen
        ),
    }


def _validate_splits(task_id: str, splits: dict[str, list[Example]]) -> None:
    """Check frozen split sizes, class balance, and cross-split uniqueness."""
    seen: set[tuple[int, ...]] = set()
    expected_counts = {
        "train": TRAIN_COUNT,
        "validation": VALIDATION_COUNT,
        "test": TEST_COUNT,
    }
    for split_name, examples in splits.items():
        expected_conditions = (
            TRAIN_BUCKETS[task_id]
            if split_name in ("train", "validation")
            else TEST_BUCKETS[task_id]
        )
        for condition in expected_conditions:
            condition_examples = [
                example
                for example in examples
                if example.condition == condition
            ]
            if len(condition_examples) != expected_counts[split_name]:
                raise ValueError(
                    f"{task_id} {split_name} {condition}: expected "
                    f"{expected_counts[split_name]} examples, got "
                    f"{len(condition_examples)}"
                )
            labels = [example.label for example in condition_examples]
            if labels.count(0) != labels.count(1):
                raise ValueError(
                    f"{task_id} {split_name} {condition}: labels are not balanced"
                )
        for example in examples:
            if example.tokens in seen:
                raise ValueError(
                    f"{task_id}: duplicate input across splits in {split_name}"
                )
            if task_id == "TG-L03":
                load = 4
                reference_name = "exact_key_value_lookup"
            elif task_id == "TG-L06":
                load, _ = _parse_condition(task_id, example.condition)
                reference_name = "exact_key_value_lookup"
            elif task_id == "TG-L04":
                load = 0
                reference_name = "first_cue"
            else:
                load = 0
                reference_name = "finite_state_reference"
            if example.controls != _baseline_controls(
                task_id, example.tokens, load
            ):
                raise ValueError(f"{task_id}: baseline is not token-derived")
            if example.controls[reference_name] != example.label:
                raise ValueError(
                    f"{task_id}: reference rule disagrees with target label"
                )
            if task_id == "TG-L05":
                _, order_split = _state_condition(example.condition)
                has_heldout_order = any(
                    example.tokens[index : index + 2] == HELD_OUT_STATE_ORDER
                    for index in range(len(example.tokens) - 1)
                )
                if (order_split == "heldout") != has_heldout_order:
                    raise ValueError(
                        "TG-L05 sequence does not match its order split"
                    )
            seen.add(example.tokens)


def _batch(
    examples: list[Example], indices: list[int]
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    lengths = torch.tensor(
        [len(examples[index].tokens) for index in indices], dtype=torch.long
    )
    tokens = torch.zeros((len(indices), int(lengths.max())), dtype=torch.long)
    labels = torch.tensor(
        [examples[index].label for index in indices], dtype=torch.long
    )
    for row, index in enumerate(indices):
        sequence = examples[index].tokens
        tokens[row, : len(sequence)] = torch.tensor(sequence, dtype=torch.long)
    return tokens, lengths, labels


def _build_model(model_name: str, seed: int) -> nn.Module:
    torch.manual_seed(seed)
    if model_name == "signature_d2":
        return KSKBLSequenceClassifier(
            KSKBLConfig(
                vocab_size=VOCAB_SIZE,
                embedding_dim=4,
                signature_depth=2,
                num_classes=2,
                padding_idx=0,
                append_clock=True,
            )
        )
    return GRUControl()


def _evaluate(
    model: nn.Module,
    examples: list[Example],
    batch_size: int = BATCH_SIZE,
) -> dict[str, dict[str, float | int]]:
    model.eval()
    grouped: dict[str, list[int]] = {}
    for index, example in enumerate(examples):
        grouped.setdefault(example.bucket, []).append(index)
    metrics: dict[str, dict[str, float | int]] = {}
    with torch.inference_mode():
        for bucket, indices in sorted(grouped.items()):
            weighted_loss = 0.0
            correct = 0
            for start in range(0, len(indices), batch_size):
                batch_indices = indices[start : start + batch_size]
                tokens, lengths, labels = _batch(examples, batch_indices)
                logits = model(tokens, lengths)
                loss = nn.functional.cross_entropy(logits, labels)
                weighted_loss += float(loss) * len(batch_indices)
                correct += int((logits.argmax(-1) == labels).sum())
            metrics[bucket] = {
                "examples": len(indices),
                "loss": weighted_loss / len(indices),
                "accuracy": correct / len(indices),
            }
    return metrics


def _baseline_metrics(
    examples: list[Example],
) -> dict[str, dict[str, float | int]]:
    grouped: dict[str, list[Example]] = {}
    for example in examples:
        grouped.setdefault(example.bucket, []).append(example)
    result: dict[str, dict[str, float | int]] = {}
    for bucket, rows in sorted(grouped.items()):
        names = sorted(rows[0].controls)
        result[bucket] = {
            name: sum(row.controls[name] == row.label for row in rows)
            / len(rows)
            for name in names
        }
    return result


def _run_model(
    task_id: str,
    model_name: str,
    seed: int,
    splits: dict[str, list[Example]],
) -> dict[str, Any]:
    model_seed = seed + (0 if model_name == "signature_d2" else 500)
    model = _build_model(model_name, model_seed)
    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=SIGNATURE_LR if model_name == "signature_d2" else GRU_LR,
    )
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    indices = list(range(len(splits["train"])))
    rng = random.Random(seed + 701)
    max_gradient_norm = 0.0
    updates = 0
    started = time.perf_counter()
    for _ in range(EPOCHS):
        model.train()
        rng.shuffle(indices)
        for start in range(0, len(indices), BATCH_SIZE):
            batch_indices = indices[start : start + BATCH_SIZE]
            tokens, lengths, labels = _batch(splits["train"], batch_indices)
            optimizer.zero_grad(set_to_none=True)
            logits = model(tokens, lengths)
            loss = nn.functional.cross_entropy(logits, labels)
            if not torch.isfinite(loss):
                raise FloatingPointError("non-finite training loss")
            loss.backward()
            squared_norm = sum(
                float(parameter.grad.detach().square().sum())
                for parameter in model.parameters()
                if parameter.grad is not None
            )
            gradient_norm = math.sqrt(squared_norm)
            if not math.isfinite(gradient_norm):
                raise FloatingPointError("non-finite gradient norm")
            max_gradient_norm = max(max_gradient_norm, gradient_norm)
            optimizer.step()
            updates += 1
    elapsed = time.perf_counter() - started
    metrics = {split: _evaluate(model, rows) for split, rows in splits.items()}
    all_finite = all(
        math.isfinite(float(bucket_metrics[key]))
        for split_metrics in metrics.values()
        for bucket_metrics in split_metrics.values()
        for key in ("loss", "accuracy")
    )
    if not all_finite:
        raise FloatingPointError("non-finite evaluation metric")
    return {
        "task_id": task_id,
        "model": model_name,
        "seed": seed,
        "status": "PASS",
        "parameter_count": parameter_count,
        "epochs": EPOCHS,
        "updates": updates,
        "max_gradient_norm": max_gradient_norm,
        "training_seconds": elapsed,
        "metrics": metrics,
        "test_baselines": _baseline_metrics(splits["test"]),
    }


def _json_examples(examples: list[Example]) -> list[dict[str, Any]]:
    return [asdict(example) for example in examples]


def _hash_json(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def run_experiment(output_prefix: Path) -> dict[str, Any]:
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    result_rows: list[dict[str, Any]] = []
    split_hashes: dict[str, str] = {}
    raw_paths: list[str] = []
    failures: list[dict[str, str | int]] = []
    raw_prefix = output_prefix.with_name(output_prefix.name + "-raw")
    try:
        for seed in SEEDS:
            raw_seed: dict[str, Any] = {"seed": seed, "tasks": {}}
            seed_splits: dict[str, dict[str, list[Example]]] = {}
            raw_path = raw_prefix.with_name(
                f"{raw_prefix.name}-seed-{seed}.json"
            )
            raw_path.parent.mkdir(parents=True, exist_ok=True)
            raw_path.write_text(
                json.dumps(raw_seed, indent=2) + "\n", encoding="utf-8"
            )
            raw_paths.append(raw_path.as_posix())
            for task_id in TRAIN_BUCKETS:
                splits = _make_task_splits(task_id, seed)
                _validate_splits(task_id, splits)
                seed_splits[task_id] = splits
                raw_splits = {
                    name: _json_examples(examples)
                    for name, examples in splits.items()
                }
                raw_seed["tasks"][task_id] = raw_splits
                for split_name, values in raw_splits.items():
                    split_hashes[f"{seed}/{task_id}/{split_name}"] = _hash_json(
                        values
                    )
                raw_path.write_text(
                    json.dumps(raw_seed, indent=2) + "\n", encoding="utf-8"
                )
            for task_id, splits in seed_splits.items():
                for model_name in ("signature_d2", "gru_control"):
                    try:
                        result_rows.append(
                            _run_model(task_id, model_name, seed, splits)
                        )
                    except Exception as caught:
                        failure = {
                            "task_id": task_id,
                            "model": model_name,
                            "seed": seed,
                            "status": "FAIL",
                            "error": f"{type(caught).__name__}: {caught}",
                        }
                        result_rows.append(failure)
                        failures.append(failure)
    finally:
        torch.set_num_threads(previous_threads)

    summaries: dict[str, Any] = {}
    for task_id in TRAIN_BUCKETS:
        summaries[task_id] = {}
        for model_name in ("signature_d2", "gru_control"):
            rows = [
                row
                for row in result_rows
                if row["task_id"] == task_id and row["model"] == model_name
            ]
            buckets = sorted(
                {
                    bucket
                    for row in rows
                    for bucket in row.get("metrics", {}).get("test", {})
                }
            )
            summaries[task_id][model_name] = {
                bucket: {
                    "mean_test_accuracy": statistics.mean(
                        row.get("metrics", {})["test"][bucket]["accuracy"]
                        for row in rows
                        if bucket in row.get("metrics", {}).get("test", {})
                    ),
                    "sample_std_test_accuracy": (
                        statistics.stdev(
                            row.get("metrics", {})["test"][bucket]["accuracy"]
                            for row in rows
                            if bucket in row.get("metrics", {}).get("test", {})
                        )
                        if sum(
                            bucket in row.get("metrics", {}).get("test", {})
                            for row in rows
                        )
                        >= 2
                        else None
                    ),
                }
                for bucket in buckets
            }

    commit, dirty = git_metadata()
    return {
        "test_id": "TG-L03-L06",
        "test_ids": list(TRAIN_BUCKETS),
        "scope": "exploratory-multi-seed-synthetic-learning-capability",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": "FAIL" if failures else "PASS",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "environment": {
            "platform": sys.platform,
            "python": sys.version,
            "torch": torch.__version__,
            "numpy": numpy.__version__,
            "device": "cpu",
            "torch_num_threads": 1,
        },
        "command_argv": [sys.executable, *sys.argv],
        "configuration": {
            "seeds": list(SEEDS),
            "train_buckets": TRAIN_BUCKETS,
            "test_buckets": TEST_BUCKETS,
            "train_examples_per_bucket": TRAIN_COUNT,
            "validation_examples_per_bucket": VALIDATION_COUNT,
            "test_examples_per_bucket": TEST_COUNT,
            "epochs": EPOCHS,
            "batch_size": BATCH_SIZE,
            "signature_learning_rate": SIGNATURE_LR,
            "gru_learning_rate": GRU_LR,
            "hyperparameter_search": "none",
        },
        "results": result_rows,
        "failures": failures,
        "summary": summaries,
        "split_sha256": split_hashes,
        "raw_data_files": raw_paths,
        "source_hashes": source_hashes(
            (
                Path("kskbl/config.py"),
                Path("kskbl/core.py"),
                Path("kskbl/model.py"),
                Path(
                    "experiments/synthetic/registered_learning_capabilities.py"
                ),
                Path("research/protocols/TG-L03-L06_LEARNING_TASKS.md"),
            )
        ),
        "limitations": [
            "This is an exploratory capability study, not a confirmatory claim.",
            "No accuracy threshold or KSKBL-over-baseline superiority claim was preregistered.",
            "L01 sequence copy and L02 selective copy are not covered by this classification-only script.",
            "The measured GRU and signature models have different parameter counts.",
            "TG-L05 length-by-order-by-transition strata are reported as generated and may be class-imbalanced.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    args = parser.parse_args()
    started = datetime.now(timezone.utc)
    commit, dirty = git_metadata()
    status = "PASS"
    error = ""
    try:
        record = run_experiment(args.output_prefix)
        status = str(record["status"])
        record["started_utc"] = started.isoformat()
        record["finished_utc"] = datetime.now(timezone.utc).isoformat()
        record["git_commit"] = commit
        record["working_tree_dirty_at_start"] = dirty
    except Exception as caught:  # Record failed exploratory attempts too.
        status = "FAIL"
        error = f"{type(caught).__name__}: {caught}"
        record = {
            "test_id": "TG-L03-L06",
            "test_ids": list(TRAIN_BUCKETS),
            "scope": "exploratory-multi-seed-synthetic-learning-capability",
            "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
            "status": status,
            "started_utc": started.isoformat(),
            "finished_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit,
            "working_tree_dirty_at_start": dirty,
            "error": error,
        }
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    args.output_prefix.with_suffix(".json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    args.output_prefix.with_suffix(".txt").write_text(
        json.dumps(
            {
                "test_ids": record.get("test_ids"),
                "status": record["status"],
                "error": record.get("error", ""),
                "summary": record.get("summary", {}),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "test_ids": record.get("test_ids"),
                "status": record["status"],
                "output": str(args.output_prefix.with_suffix(".json")),
                "raw_data": record.get("raw_data_files", []),
                "error": record.get("error", ""),
            },
            indent=2,
        )
    )
    raise SystemExit(status != "PASS")


if __name__ == "__main__":
    main()
