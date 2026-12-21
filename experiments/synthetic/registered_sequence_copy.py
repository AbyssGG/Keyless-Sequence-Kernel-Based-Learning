"""Run registered TG-L01/L02 sequence-copy diagnostics."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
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
from kskbl.core import TruncatedSignatureCore

SEEDS = (20261241, 20261242, 20261243)
ITEM_COUNTS = (4, 8, 16)
TRAIN_COUNT = 96
VALIDATION_COUNT = 48
TEST_COUNT = 96
EPOCHS = 40
BATCH_SIZE = 64
SIGNATURE_LR = 0.03
GRU_LR = 0.01
INPUT_VOCAB_SIZE = 8
EMBEDDING_DIM = 4
MAX_OUTPUT_ITEMS = max(ITEM_COUNTS)
OUTPUT_STEPS = MAX_OUTPUT_ITEMS + 1
OUTPUT_VOCAB_SIZE = 6
INPUT_EOS = 7
OUTPUT_EOS = 5

TASKS = ("TG-L01", "TG-L02")
CONDITIONS = {
    task_id: tuple(f"items_{count}" for count in ITEM_COUNTS)
    for task_id in TASKS
}


@dataclass(frozen=True)
class Example:
    """One source stream and its padded-output target contract."""

    tokens: tuple[int, ...]
    targets: tuple[int, ...]
    reference: tuple[int, ...]
    condition: str
    bucket: str


class KernelSequenceOutput(nn.Module):
    """Fixed-feature signature model with a parallel sequence readout."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(
            INPUT_VOCAB_SIZE, EMBEDDING_DIM, padding_idx=0
        )
        self.core = TruncatedSignatureCore(
            path_dim=EMBEDDING_DIM + 1,
            depth=2,
        )
        self.output_head = nn.Linear(
            self.core.feature_size,
            OUTPUT_STEPS * OUTPUT_VOCAB_SIZE,
        )

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        embedded = self.embedding(token_ids)
        clock = torch.ones_like(embedded[..., :1])
        increments = torch.cat((embedded, clock), dim=-1)
        mask = torch.arange(
            token_ids.shape[1], device=token_ids.device
        ).unsqueeze(0) < lengths.unsqueeze(1)
        prefixes, _ = self.core(increments, mask=mask)
        rows = torch.arange(token_ids.shape[0], device=token_ids.device)
        final_features = prefixes[rows, lengths - 1]
        logits = self.output_head(final_features)
        return logits.reshape(-1, OUTPUT_STEPS, OUTPUT_VOCAB_SIZE)


class GRUSequenceOutput(nn.Module):
    """Small recurrent comparison with the same parallel output-slot head."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(
            INPUT_VOCAB_SIZE, EMBEDDING_DIM, padding_idx=0
        )
        self.gru = nn.GRU(EMBEDDING_DIM, 16, batch_first=True)
        self.output_head = nn.Linear(16, OUTPUT_STEPS * OUTPUT_VOCAB_SIZE)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        embedded = self.embedding(token_ids)
        packed = pack_padded_sequence(
            embedded,
            lengths.cpu(),
            batch_first=True,
            enforce_sorted=False,
        )
        _, hidden = self.gru(packed)
        logits = self.output_head(hidden[-1])
        return logits.reshape(-1, OUTPUT_STEPS, OUTPUT_VOCAB_SIZE)


def _reference_output(task_id: str, tokens: tuple[int, ...]) -> tuple[int, ...]:
    """Parse the source stream without using its target field."""
    if not tokens or tokens[-1] != INPUT_EOS:
        raise ValueError("input must end with the registered EOS token")
    source = tokens[:-1]
    if task_id == "TG-L01":
        values = source
    elif task_id == "TG-L02":
        if len(source) % 2:
            raise ValueError(
                "selective-copy input must contain value/marker pairs"
            )
        values = tuple(
            value
            for value, selector in zip(source[::2], source[1::2])
            if selector == 5
        )
        if any(selector not in (5, 6) for selector in source[1::2]):
            raise ValueError("unknown selective-copy marker")
    else:
        raise ValueError(f"unknown task: {task_id}")
    if any(value not in (1, 2, 3, 4) for value in values):
        raise ValueError("output contains a token outside the data vocabulary")
    return tuple(values) + (OUTPUT_EOS,)


def _make_example(
    task_id: str,
    condition: str,
    rng: random.Random,
) -> Example:
    item_count = int(condition.split("_")[1])
    values = tuple(rng.randint(1, 4) for _ in range(item_count))
    if task_id == "TG-L01":
        source = values
    elif task_id == "TG-L02":
        selectors = tuple(rng.choice((5, 6)) for _ in range(item_count))
        source = tuple(
            token for pair in zip(values, selectors) for token in pair
        )
    else:
        raise ValueError(f"unknown task: {task_id}")
    tokens = tuple(source) + (INPUT_EOS,)
    reference = _reference_output(task_id, tokens)
    return Example(
        tokens=tokens,
        targets=reference,
        reference=reference,
        condition=condition,
        bucket=condition,
    )


def _make_task_splits(task_id: str, seed: int) -> dict[str, list[Example]]:
    """Create disjoint, fixed-count example splits for each item count."""
    seen: set[tuple[int, ...]] = set()
    splits: dict[str, list[Example]] = {}
    split_specs = (
        ("train", TRAIN_COUNT, 11),
        ("validation", VALIDATION_COUNT, 23),
        ("test", TEST_COUNT, 37),
    )
    for split_name, count, offset in split_specs:
        examples: list[Example] = []
        for condition_index, condition in enumerate(CONDITIONS[task_id]):
            rng = random.Random(seed + offset + 1009 * condition_index)
            bucket_rows: list[Example] = []
            while len(bucket_rows) < count:
                example = _make_example(task_id, condition, rng)
                if example.tokens in seen:
                    continue
                seen.add(example.tokens)
                bucket_rows.append(example)
            examples.extend(bucket_rows)
        splits[split_name] = examples
    return splits


def _validate_splits(
    task_id: str,
    splits: dict[str, list[Example]],
) -> None:
    """Verify counts, cross-split uniqueness, and token-derived targets."""
    seen: set[tuple[int, ...]] = set()
    expected_count = {
        "train": TRAIN_COUNT,
        "validation": VALIDATION_COUNT,
        "test": TEST_COUNT,
    }
    for split_name, examples in splits.items():
        for condition in CONDITIONS[task_id]:
            rows = [
                example
                for example in examples
                if example.condition == condition
            ]
            if len(rows) != expected_count[split_name]:
                raise ValueError(
                    f"{task_id} {split_name} {condition}: expected "
                    f"{expected_count[split_name]}, got {len(rows)}"
                )
        for example in examples:
            if example.tokens in seen:
                raise ValueError(f"{task_id}: duplicate input across splits")
            reference = _reference_output(task_id, example.tokens)
            if reference != example.reference or reference != example.targets:
                raise ValueError(f"{task_id}: token reference/target mismatch")
            if len(reference) > OUTPUT_STEPS:
                raise ValueError(f"{task_id}: target exceeds output capacity")
            seen.add(example.tokens)


def _json_examples(examples: list[Example]) -> list[dict[str, Any]]:
    return [asdict(example) for example in examples]


def _hash_json(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def _batch(
    examples: list[Example],
    indices: list[int],
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    lengths = torch.tensor(
        [len(examples[index].tokens) for index in indices], dtype=torch.long
    )
    tokens = torch.zeros((len(indices), int(lengths.max())), dtype=torch.long)
    targets = torch.zeros((len(indices), OUTPUT_STEPS), dtype=torch.long)
    target_lengths = torch.tensor(
        [len(examples[index].targets) for index in indices], dtype=torch.long
    )
    for row, index in enumerate(indices):
        example = examples[index]
        tokens[row, : len(example.tokens)] = torch.tensor(
            example.tokens, dtype=torch.long
        )
        targets[row, : len(example.targets)] = torch.tensor(
            example.targets, dtype=torch.long
        )
    return tokens, lengths, targets, target_lengths


def _build_model(model_name: str, seed: int) -> nn.Module:
    torch.manual_seed(seed)
    if model_name == "signature_d2_parallel_readout":
        return KernelSequenceOutput()
    return GRUSequenceOutput()


def _masked_loss(
    logits: torch.Tensor,
    targets: torch.Tensor,
    target_lengths: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor]:
    active = torch.arange(
        OUTPUT_STEPS,
    ).unsqueeze(
        0
    ) < target_lengths.unsqueeze(1)
    token_losses = nn.functional.cross_entropy(
        logits.reshape(-1, OUTPUT_VOCAB_SIZE),
        targets.reshape(-1),
        reduction="none",
    ).reshape_as(targets)
    loss = (token_losses * active).sum() / active.sum()
    return loss, active


def _decode_output(logits: torch.Tensor) -> tuple[int, ...] | None:
    decoded: list[int] = []
    for token in logits.argmax(-1).tolist():
        if token == OUTPUT_EOS:
            return tuple(decoded)
        if token == 0:
            return None
        decoded.append(int(token))
    return None


def _evaluate(
    model: nn.Module,
    examples: list[Example],
) -> dict[str, dict[str, float | int]]:
    model.eval()
    grouped: dict[str, list[int]] = {}
    for index, example in enumerate(examples):
        grouped.setdefault(example.bucket, []).append(index)
    result: dict[str, dict[str, float | int]] = {}
    with torch.inference_mode():
        for bucket, indices in sorted(grouped.items()):
            loss_sum = 0.0
            active_tokens = 0
            token_correct = 0
            exact_correct = 0
            for start in range(0, len(indices), BATCH_SIZE):
                batch_indices = indices[start : start + BATCH_SIZE]
                tokens, lengths, targets, target_lengths = _batch(
                    examples, batch_indices
                )
                logits = model(tokens, lengths)
                loss, active = _masked_loss(logits, targets, target_lengths)
                if not torch.isfinite(logits).all() or not torch.isfinite(loss):
                    raise FloatingPointError(
                        "non-finite evaluation output or loss"
                    )
                predictions = logits.argmax(-1)
                loss_sum += float(loss) * int(active.sum())
                active_tokens += int(active.sum())
                token_correct += int(((predictions == targets) & active).sum())
                for row, example_index in enumerate(batch_indices):
                    decoded = _decode_output(logits[row])
                    exact_correct += int(
                        decoded == examples[example_index].targets[:-1]
                    )
            result[bucket] = {
                "examples": len(indices),
                "active_target_tokens": active_tokens,
                "loss": loss_sum / active_tokens,
                "token_accuracy": token_correct / active_tokens,
                "exact_sequence_accuracy": exact_correct / len(indices),
                "reference_exact_sequence_accuracy": sum(
                    examples[index].reference == examples[index].targets
                    for index in indices
                )
                / len(indices),
            }
    return result


def _run_model(
    task_id: str,
    model_name: str,
    seed: int,
    splits: dict[str, list[Example]],
) -> dict[str, Any]:
    model_seed = seed + (
        0 if model_name == "signature_d2_parallel_readout" else 500
    )
    model = _build_model(model_name, model_seed)
    learning_rate = (
        SIGNATURE_LR
        if model_name == "signature_d2_parallel_readout"
        else GRU_LR
    )
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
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
            tokens, lengths, targets, target_lengths = _batch(
                splits["train"], batch_indices
            )
            optimizer.zero_grad(set_to_none=True)
            logits = model(tokens, lengths)
            loss, _ = _masked_loss(logits, targets, target_lengths)
            if not torch.isfinite(logits).all() or not torch.isfinite(loss):
                raise FloatingPointError("non-finite training output or loss")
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
            if not all(
                torch.isfinite(parameter).all()
                for parameter in model.parameters()
            ):
                raise FloatingPointError("non-finite model parameter")
            updates += 1
    elapsed = time.perf_counter() - started
    metrics = {
        split: _evaluate(model, examples) for split, examples in splits.items()
    }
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
    }


def run_experiment(output_prefix: Path) -> dict[str, Any]:
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    result_rows: list[dict[str, Any]] = []
    failures: list[dict[str, str | int]] = []
    split_hashes: dict[str, str] = {}
    raw_paths: list[str] = []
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
            for task_id in TASKS:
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
                for model_name in (
                    "signature_d2_parallel_readout",
                    "gru_parallel_readout",
                ):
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
    for task_id in TASKS:
        summaries[task_id] = {}
        for model_name in (
            "signature_d2_parallel_readout",
            "gru_parallel_readout",
        ):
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
            summaries[task_id][model_name] = {}
            for bucket in buckets:
                bucket_summary = {}
                for metric in (
                    "loss",
                    "token_accuracy",
                    "exact_sequence_accuracy",
                ):
                    values = [
                        row["metrics"]["test"][bucket][metric]
                        for row in rows
                        if bucket in row.get("metrics", {}).get("test", {})
                    ]
                    bucket_summary[metric] = {
                        "mean": statistics.mean(values),
                        "sample_std": (
                            statistics.stdev(values)
                            if len(values) >= 2
                            else None
                        ),
                    }
                summaries[task_id][model_name][bucket] = bucket_summary

    commit, dirty = git_metadata()
    return {
        "test_ids": list(TASKS),
        "scope": "exploratory-synthetic-sequence-output-diagnostics",
        "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
        "status": "FAIL" if failures else "PASS",
        "git_commit": commit,
        "working_tree_dirty_at_start": dirty,
        "environment": {
            "platform": sys.platform,
            "system": platform.platform(),
            "processor": platform.processor(),
            "logical_cpu_count": os.cpu_count(),
            "python": sys.version,
            "torch": torch.__version__,
            "numpy": numpy.__version__,
            "device": "cpu",
            "torch_num_threads": 1,
        },
        "command_argv": [sys.executable, *sys.argv],
        "configuration": {
            "seeds": list(SEEDS),
            "item_counts": list(ITEM_COUNTS),
            "train_examples_per_condition": TRAIN_COUNT,
            "validation_examples_per_condition": VALIDATION_COUNT,
            "test_examples_per_condition": TEST_COUNT,
            "epochs": EPOCHS,
            "batch_size": BATCH_SIZE,
            "signature_learning_rate": SIGNATURE_LR,
            "gru_learning_rate": GRU_LR,
            "hyperparameter_search": "none",
            "output_slots": OUTPUT_STEPS,
            "output_vocabulary": {
                "0": "PAD",
                "1-4": "data tokens",
                "5": "EOS",
            },
        },
        "results": result_rows,
        "failures": failures,
        "summary": summaries,
        "split_sha256": split_hashes,
        "raw_data_files": raw_paths,
        "source_hashes": source_hashes(
            (
                Path("kskbl/core.py"),
                Path("experiments/synthetic/registered_sequence_copy.py"),
                Path("research/protocols/TG-L01-L02_SEQUENCE_COPY.md"),
            )
        ),
        "limitations": [
            "The parallel sequence-output head is a research adapter, not a public package API.",
            "This does not test autoregressive decoding or stateful token generation.",
            "The signature and GRU models have different parameter counts.",
            "Synthetic sequence-copy results do not establish general sequence learning.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    args = parser.parse_args()
    started = datetime.now(timezone.utc)
    commit, dirty = git_metadata()
    try:
        record = run_experiment(args.output_prefix)
        record["started_utc"] = started.isoformat()
        record["finished_utc"] = datetime.now(timezone.utc).isoformat()
        record["git_commit"] = commit
        record["working_tree_dirty_at_start"] = dirty
    except Exception as caught:
        record = {
            "test_ids": list(TASKS),
            "scope": "exploratory-synthetic-sequence-output-diagnostics",
            "status_vocabulary": ["PASS", "FAIL", "SKIP", "BLOCKED", "NOT_RUN"],
            "status": "FAIL",
            "started_utc": started.isoformat(),
            "finished_utc": datetime.now(timezone.utc).isoformat(),
            "git_commit": commit,
            "working_tree_dirty_at_start": dirty,
            "error": f"{type(caught).__name__}: {caught}",
        }
    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    args.output_prefix.with_suffix(".json").write_text(
        json.dumps(record, indent=2) + "\n", encoding="utf-8"
    )
    summary = {
        "test_ids": record.get("test_ids"),
        "status": record["status"],
        "error": record.get("error", ""),
        "summary": record.get("summary", {}),
    }
    args.output_prefix.with_suffix(".txt").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "status": record["status"],
                "output": str(args.output_prefix.with_suffix(".json")),
                "error": record.get("error", ""),
            },
            indent=2,
        )
    )
    raise SystemExit(record["status"] != "PASS")


if __name__ == "__main__":
    main()
