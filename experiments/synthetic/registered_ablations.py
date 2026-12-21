"""Run preregistered, attributed sequence-model ablations TG-A01–A05."""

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
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from experiments.synthetic.variable_length_order import (
    MAX_SEQUENCE_LENGTH,
    MIN_SEQUENCE_LENGTH,
    SequenceSplit,
    _make_split,
    make_dataset,
)
from kskbl import TruncatedSignatureCore

TEST_IDS = ("TG-A01", "TG-A02", "TG-A03", "TG-A04", "TG-A05")
VARIABLE_LENGTH_SEEDS = (20261261, 20261262, 20261263)
FIXED_LENGTH_SEEDS = (20261271, 20261272, 20261273)
REVISED_STATE_DIMENSION_SEEDS = (20261281, 20261282, 20261283)
TRAIN_PAIRS = 1024
TEST_PAIRS = 512
UPDATES = 201
LEARNING_RATE = 0.03
LATENCY_BATCH_SIZE = 128
LATENCY_WARMUPS = 5
LATENCY_REPEATS = 31
FIXED_LENGTHS = (8, 16, 32, 64)
FIXED_TRAIN_TOKEN_BUDGET = 21504
FIXED_TEST_TOKEN_BUDGET = 6144
PAD_TOKEN_ID = 0
NUM_CLASSES = 2


class AblationClassifier(nn.Module):
    """Depth-two signature classifier with one experimentally varied choice."""

    def __init__(
        self,
        *,
        embedding_dim: int = 3,
        append_clock: bool = False,
        clock_enabled: bool = True,
        readout_hidden_dim: int = 0,
        fixed_readout_dim: int = 0,
        initialization: str = "default",
    ) -> None:
        super().__init__()
        if embedding_dim <= 0 or readout_hidden_dim < 0:
            raise ValueError("model dimensions must be nonnegative and valid")
        if initialization not in {"default", "xavier_uniform"}:
            raise ValueError("unsupported initialization")
        self.embedding_dim = embedding_dim
        self.append_clock = append_clock
        self.clock_enabled = clock_enabled
        self.embedding = nn.Embedding(
            5,
            embedding_dim,
            padding_idx=PAD_TOKEN_ID,
        )
        path_dim = embedding_dim + int(append_clock)
        self.core = TruncatedSignatureCore(path_dim=path_dim, depth=2)
        self.readout_projection: torch.Tensor
        if fixed_readout_dim:
            if fixed_readout_dim > self.core.feature_size:
                raise ValueError("fixed_readout_dim cannot exceed core width")
            if fixed_readout_dim == self.core.feature_size:
                projection = torch.eye(fixed_readout_dim)
            else:
                projection = torch.randn(
                    self.core.feature_size,
                    fixed_readout_dim,
                ) / math.sqrt(self.core.feature_size)
            self.register_buffer("readout_projection", projection)
            readout_input_dim = fixed_readout_dim
        else:
            self.register_buffer(
                "readout_projection",
                torch.empty(self.core.feature_size, 0),
            )
            readout_input_dim = self.core.feature_size
        self.hidden: nn.Linear | None
        if readout_hidden_dim:
            self.hidden = nn.Linear(readout_input_dim, readout_hidden_dim)
            self.classifier = nn.Linear(readout_hidden_dim, NUM_CLASSES)
        else:
            self.hidden = None
            self.classifier = nn.Linear(readout_input_dim, NUM_CLASSES)
        if initialization == "xavier_uniform":
            self._initialize_xavier()

    def _initialize_xavier(self) -> None:
        """Apply the preregistered Xavier initialization to trainable matrices."""
        nn.init.xavier_uniform_(self.embedding.weight)
        for module in (self.hidden, self.classifier):
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
        with torch.no_grad():
            self.embedding.weight[PAD_TOKEN_ID].zero_()

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Return sequence logits using only valid causal prefixes."""
        increments = self.embedding(token_ids)
        if self.append_clock:
            clock = torch.ones_like(increments[..., :1])
            if not self.clock_enabled:
                clock.zero_()
            increments = torch.cat((increments, clock), dim=-1)
        valid = (
            torch.arange(token_ids.shape[1], device=token_ids.device)
            .unsqueeze(0)
            .lt(lengths.to(token_ids.device).unsqueeze(1))
        )
        prefix_features, _ = self.core(increments, mask=valid)
        rows = torch.arange(token_ids.shape[0], device=token_ids.device)
        final = prefix_features[rows, lengths.to(token_ids.device) - 1]
        if self.readout_projection.shape[1] > 0:
            final = final @ self.readout_projection
        if self.hidden is not None:
            final = torch.relu(self.hidden(final))
        return cast(torch.Tensor, self.classifier(final))


def _git_commit() -> str | None:
    """Return the active Git revision when available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _source_hashes() -> dict[str, str]:
    """Hash the runner, source implementation, task generator, and protocol."""
    root = Path(__file__).resolve().parents[2]
    paths = (
        "experiments/synthetic/registered_ablations.py",
        "experiments/synthetic/attributed_baseline_comparison.py",
        "experiments/synthetic/sequence_order.py",
        "experiments/synthetic/variable_length_order.py",
        "kskbl/config.py",
        "kskbl/core.py",
        "kskbl/model.py",
        "research/protocols/TG-A01-A05_ABLATIONS.md",
    )
    return {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in paths
    }


def _sample_working_set() -> int:
    """Return a typed process-wide working-set reading or fail the condition."""
    sample = _process_working_set_bytes()
    if sample is None:
        raise RuntimeError("process working-set measurement is unavailable")
    return sample


def _canonical_hash(payload: dict[str, object]) -> str:
    """Return SHA-256 of a stable JSON representation."""
    contents = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(contents).hexdigest()


def _split_payload(split: SequenceSplit) -> dict[str, object]:
    """Serialize the exact tensors that define a generated split."""
    return {
        "tokens": split.tokens.tolist(),
        "lengths": split.lengths.tolist(),
        "labels": split.labels.tolist(),
    }


def _save_split(
    split: SequenceSplit,
    output_path: Path,
) -> tuple[str, str]:
    """Archive a raw split and return its canonical hash and relative path."""
    payload = _split_payload(split)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(payload, indent=2) + "\n",
        encoding="utf-8",
    )
    return _canonical_hash(payload), output_path.as_posix()


def _fixed_length_split(
    rng: random.Random,
    length: int,
    pair_count: int,
    seen_pairs: set[tuple[tuple[int, ...], tuple[int, ...]]],
) -> SequenceSplit:
    """Generate balanced, unique reversal pairs at one exact length."""
    pair_capacity = length * (length - 1) * (2 ** (length - 3))
    maximum_attempts = max(10000, pair_capacity * 100)
    sequences: list[tuple[int, ...]] = []
    labels: list[int] = []
    attempts = 0
    while len(sequences) < 2 * pair_count:
        attempts += 1
        if attempts > maximum_attempts:
            raise RuntimeError(
                f"length {length} sampler exceeded its finite proposal bound"
            )
        sequence = [rng.choice((3, 4)) for _ in range(length)]
        first, second = rng.sample(range(length), 2)
        sequence[first] = 1
        sequence[second] = 2
        forward = tuple(sequence)
        reverse = tuple(reversed(forward))
        pair = (forward, reverse) if forward < reverse else (reverse, forward)
        if pair in seen_pairs:
            continue
        seen_pairs.add(pair)
        for item in (forward, reverse):
            sequences.append(item)
            labels.append(int(item.index(1) < item.index(2)))
    token_ids = torch.tensor(sequences, dtype=torch.long)
    lengths = torch.full((len(sequences),), length, dtype=torch.long)
    return SequenceSplit(
        tokens=token_ids,
        labels=torch.tensor(labels, dtype=torch.long),
        lengths=lengths,
    )


def _make_fixed_length_data(seed: int) -> dict[int, dict[str, SequenceSplit]]:
    """Create token-budget-controlled train/test splits for TG-A05."""
    rng = random.Random(seed)
    seen_pairs: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    data: dict[int, dict[str, SequenceSplit]] = {}
    for length in FIXED_LENGTHS:
        train_pair_count = FIXED_TRAIN_TOKEN_BUDGET // (2 * length)
        test_pair_count = FIXED_TEST_TOKEN_BUDGET // (2 * length)
        pair_capacity = length * (length - 1) * (2 ** (length - 3))
        if train_pair_count + test_pair_count > pair_capacity:
            raise ValueError(
                f"length {length} requests {train_pair_count + test_pair_count} "
                f"unique reversal pairs, exceeding capacity {pair_capacity}"
            )
        data[length] = {
            "train": _fixed_length_split(
                rng,
                length,
                train_pair_count,
                seen_pairs,
            ),
            "test": _fixed_length_split(
                rng,
                length,
                test_pair_count,
                seen_pairs,
            ),
        }
    return data


def _conditions(test_id: str) -> list[dict[str, object]]:
    """Return the frozen conditions for one registered ablation."""
    if test_id == "TG-A01":
        return [
            {
                "name": "clock_on",
                "embedding_dim": 3,
                "append_clock": True,
                "clock_enabled": True,
            },
            {
                "name": "clock_removed_zero_channel",
                "embedding_dim": 3,
                "append_clock": True,
                "clock_enabled": False,
            },
        ]
    if test_id == "TG-A02":
        return [
            {
                "name": f"embedding_dim_{width}",
                "embedding_dim": width,
                "append_clock": True,
                "clock_enabled": True,
                "fixed_readout_dim": 13,
            }
            for width in (2, 3, 4, 6)
        ]
    if test_id == "TG-A03":
        return [
            {
                "name": f"readout_hidden_{width}",
                "embedding_dim": 3,
                "append_clock": False,
                "clock_enabled": False,
                "readout_hidden_dim": width,
            }
            for width in (0, 4, 16, 64)
        ]
    if test_id == "TG-A04":
        return [
            {
                "name": name,
                "embedding_dim": 3,
                "append_clock": False,
                "clock_enabled": False,
                "initialization": name,
            }
            for name in ("default", "xavier_uniform")
        ]
    if test_id == "TG-A05":
        return [
            {
                "name": f"length_{length}",
                "embedding_dim": 3,
                "append_clock": False,
                "clock_enabled": False,
                "sequence_length": length,
            }
            for length in FIXED_LENGTHS
        ]
    raise ValueError(f"unsupported test id: {test_id}")


def _new_model(spec: dict[str, object], seed: int) -> AblationClassifier:
    """Create one specified model with a deterministic initialization seed."""
    torch.manual_seed(seed)
    return AblationClassifier(
        embedding_dim=cast(int, spec["embedding_dim"]),
        append_clock=bool(spec["append_clock"]),
        clock_enabled=bool(spec["clock_enabled"]),
        readout_hidden_dim=cast(int, spec.get("readout_hidden_dim", 0)),
        fixed_readout_dim=cast(int, spec.get("fixed_readout_dim", 0)),
        initialization=str(spec.get("initialization", "default")),
    )


def _evaluate(
    model: AblationClassifier,
    split: SequenceSplit,
) -> tuple[float, float, bool]:
    """Return finite loss, accuracy, and output status for a frozen split."""
    model.eval()
    with torch.inference_mode():
        logits = model(split.tokens, split.lengths)
        finite = bool(torch.isfinite(logits).all())
        loss = nn.functional.cross_entropy(logits, split.labels)
        finite = finite and bool(torch.isfinite(loss))
        accuracy = float((logits.argmax(dim=-1) == split.labels).float().mean())
    if not finite:
        raise FloatingPointError("non-finite model output or evaluation loss")
    return float(loss), accuracy, finite


def _measure_condition(
    model: AblationClassifier,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
) -> dict[str, object]:
    """Fit a single condition and retain per-update resource samples."""
    rss_samples = [_sample_working_set()]
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    saved_tensor_peak = 0
    initial_loss: float | None = None
    gradients_finite = True
    started = time.perf_counter()
    for update in range(UPDATES):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        saved_tensor_bytes = 0

        def pack_saved_tensor(tensor: torch.Tensor) -> torch.Tensor:
            nonlocal saved_tensor_bytes
            saved_tensor_bytes += tensor.numel() * tensor.element_size()
            return tensor

        with torch.autograd.graph.saved_tensors_hooks(
            pack_saved_tensor,
            lambda tensor: tensor,
        ):
            logits = model(train_split.tokens, train_split.lengths)
            if not bool(torch.isfinite(logits).all()):
                raise FloatingPointError(
                    f"non-finite logits at optimizer update {update + 1}"
                )
            loss = loss_function(logits, train_split.labels)
            if not bool(torch.isfinite(loss)):
                raise FloatingPointError(
                    f"non-finite loss at optimizer update {update + 1}"
                )
            if initial_loss is None:
                initial_loss = float(loss.detach())
            loss.backward()
        saved_tensor_peak = max(saved_tensor_peak, saved_tensor_bytes)
        gradients_finite = all(
            parameter.grad is None or bool(torch.isfinite(parameter.grad).all())
            for parameter in model.parameters()
        )
        if not gradients_finite:
            raise FloatingPointError(
                f"non-finite gradient at optimizer update {update + 1}"
            )
        optimizer.step()
        if not all(
            bool(torch.isfinite(parameter).all())
            for parameter in model.parameters()
        ):
            raise FloatingPointError(
                f"non-finite parameter at optimizer update {update + 1}"
            )
        rss_samples.append(_sample_working_set())
    training_seconds = time.perf_counter() - started

    train_loss, train_accuracy, train_finite = _evaluate(model, train_split)
    test_loss, test_accuracy, test_finite = _evaluate(model, test_split)
    model.eval()
    latency_tokens = test_split.tokens[:LATENCY_BATCH_SIZE]
    latency_lengths = test_split.lengths[:LATENCY_BATCH_SIZE]
    latency_samples: list[float] = []
    with torch.inference_mode():
        for _ in range(LATENCY_WARMUPS):
            model(latency_tokens, latency_lengths)
        for _ in range(LATENCY_REPEATS):
            start = time.perf_counter()
            model(latency_tokens, latency_lengths)
            latency_samples.append((time.perf_counter() - start) * 1000.0)
    ordered_latency = sorted(latency_samples)
    p95_index = math.ceil(0.95 * len(ordered_latency)) - 1
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    classifier_parameter_count = sum(
        parameter.numel()
        for parameter in list(model.classifier.parameters())
        + ([] if model.hidden is None else list(model.hidden.parameters()))
    )
    embedding_parameter_count = sum(
        parameter.numel() for parameter in model.embedding.parameters()
    )
    parameter_bytes = sum(
        parameter.numel() * parameter.element_size()
        for parameter in model.parameters()
    )
    buffer_bytes = sum(
        buffer.numel() * buffer.element_size() for buffer in model.buffers()
    )
    feature_size = model.core.feature_size
    batch_size, sequence_length = train_split.tokens.shape
    state_bytes_per_sequence = (
        feature_size * torch.tensor([], dtype=torch.float32).element_size()
    )
    return {
        "status": "PASS"
        if train_finite and test_finite and gradients_finite
        else "FAIL",
        "initial_train_loss": initial_loss,
        "final_train_loss": train_loss,
        "train_accuracy": train_accuracy,
        "test_loss": test_loss,
        "test_accuracy": test_accuracy,
        "optimizer_updates": UPDATES,
        "gradient_values_finite": gradients_finite,
        "parameter_count": parameter_count,
        "classifier_parameter_count": classifier_parameter_count,
        "embedding_parameter_count": embedding_parameter_count,
        "parameter_bytes": parameter_bytes,
        "buffer_bytes": buffer_bytes,
        "training_seconds": training_seconds,
        "train_sequences_per_second": batch_size * UPDATES / training_seconds,
        "train_valid_tokens_per_second": (
            int(train_split.lengths.sum()) * UPDATES / training_seconds
        ),
        "core_feature_size": feature_size,
        "readout_input_dim": model.classifier.in_features,
        "readout_projection_shape": list(model.readout_projection.shape),
        "readout_projection_registered_buffer": any(
            name == "readout_projection" for name, _ in model.named_buffers()
        ),
        "readout_projection_in_state_dict": (
            "readout_projection" in model.state_dict()
        ),
        "state_bytes_per_sequence_fp32": state_bytes_per_sequence,
        "state_bytes_per_batch_fp32": state_bytes_per_sequence * batch_size,
        "activation_output_bytes_full_sequence_fp32": (
            batch_size * sequence_length * feature_size * 4
        ),
        "autograd_saved_tensor_bytes_peak_update": saved_tensor_peak,
        "readout_projection_sha256": hashlib.sha256(
            json.dumps(
                model.readout_projection.tolist(),
                separators=(",", ":"),
            ).encode("utf-8")
        ).hexdigest(),
        "autograd_memory_scope": (
            "Sum of tensors reported to saved_tensors_hooks at one update; "
            "includes tensors retained by autograd, not a total live peak."
        ),
        "inference_batch_size": int(latency_tokens.shape[0]),
        "inference_padded_length": int(latency_tokens.shape[1]),
        "inference_latency_samples_ms": latency_samples,
        "inference_latency_median_ms": statistics.median(ordered_latency),
        "inference_latency_p95_ms": ordered_latency[p95_index],
        "process_working_set_start_bytes": rss_samples[0],
        "process_working_set_peak_sampled_bytes": max(rss_samples),
        "process_working_set_samples_bytes": rss_samples,
        "memory_measurement_scope": (
            "Process-wide sampled working set including allocator retention "
            "and prior conditions; not an isolated model peak."
        ),
    }


def _summarize(
    runs: list[dict[str, object]],
    condition_names: list[str],
) -> dict[str, dict[str, dict[str, float]]]:
    """Summarize per-condition outcomes with mean and population SD."""
    metrics = (
        "test_accuracy",
        "test_loss",
        "training_seconds",
        "inference_latency_median_ms",
        "inference_latency_p95_ms",
        "parameter_count",
        "state_bytes_per_sequence_fp32",
        "activation_output_bytes_full_sequence_fp32",
        "autograd_saved_tensor_bytes_peak_update",
    )
    summary: dict[str, dict[str, dict[str, float]]] = {}
    for name in condition_names:
        measurements: list[dict[str, object]] = []
        for run in runs:
            conditions = cast(dict[str, dict[str, object]], run["conditions"])
            if name in conditions and conditions[name].get("status") == "PASS":
                measurements.append(conditions[name])
        summary[name] = {
            metric: {
                "mean": statistics.mean(
                    [cast(float, item[metric]) for item in measurements]
                ),
                "population_standard_deviation": statistics.pstdev(
                    [cast(float, item[metric]) for item in measurements]
                ),
            }
            for metric in metrics
            if measurements and metric in measurements[0]
        }
    return summary


def run_test(
    test_id: str,
    output_path: Path,
    seed_override: tuple[int, ...] | None = None,
) -> dict[str, object]:
    """Execute one ablation group and return its complete run record."""
    if test_id not in TEST_IDS:
        raise ValueError(f"unknown registered test: {test_id}")
    dirty_at_start = _working_tree_dirty()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    specs = _conditions(test_id)
    names = [str(spec["name"]) for spec in specs]
    if seed_override is not None:
        seeds = seed_override
    elif test_id == "TG-A05":
        seeds = FIXED_LENGTH_SEEDS
    else:
        seeds = VARIABLE_LENGTH_SEEDS
    split_root = output_path.parent / "raw-splits"
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    runs: list[dict[str, object]] = []
    failures: list[dict[str, object]] = []
    try:
        for seed_index, seed in enumerate(seeds):
            if test_id == "TG-A05":
                fixed_data = _make_fixed_length_data(seed)
                split_hashes: dict[str, object] = {}
                split_files: dict[str, dict[str, str]] = {}
                for length, splits in fixed_data.items():
                    split_hashes[str(length)] = {}
                    split_files[str(length)] = {}
                    for split_name, split in splits.items():
                        split_hash, rel_path = _save_split(
                            split,
                            split_root
                            / f"fixed-length-seed-{seed}-length-{length}-{split_name}.json",
                        )
                        cast(dict[str, str], split_hashes[str(length)])[
                            split_name
                        ] = split_hash
                        split_files[str(length)][split_name] = rel_path
                run_conditions: dict[str, dict[str, object]] = {}
                for spec in (
                    specs if seed_index % 2 == 0 else list(reversed(specs))
                ):
                    name = str(spec["name"])
                    length = cast(int, spec["sequence_length"])
                    split_pair = fixed_data[length]
                    model = _new_model(spec, seed)
                    try:
                        run_conditions[name] = _measure_condition(
                            model,
                            split_pair["train"],
                            split_pair["test"],
                        )
                    except Exception as error:
                        run_conditions[name] = {
                            "status": "FAIL",
                            "error_type": type(error).__name__,
                            "error_message": str(error),
                            "condition": spec,
                        }
                        failures.append(
                            {
                                "seed": seed,
                                "condition": name,
                                "error_type": type(error).__name__,
                            }
                        )
                        break
                runs.append(
                    {
                        "seed": seed,
                        "split_sha256_by_length": split_hashes,
                        "raw_split_files_by_length": split_files,
                        "sequence_counts_by_length": {
                            str(length): {
                                split_name: int(split.tokens.shape[0])
                                for split_name, split in splits.items()
                            }
                            for length, splits in fixed_data.items()
                        },
                        "valid_token_counts_by_length": {
                            str(length): {
                                split_name: int(split.lengths.sum())
                                for split_name, split in splits.items()
                            }
                            for length, splits in fixed_data.items()
                        },
                        "condition_order": [
                            str(spec["name"])
                            for spec in (
                                specs
                                if seed_index % 2 == 0
                                else list(reversed(specs))
                            )
                        ],
                        "conditions": run_conditions,
                    }
                )
            else:
                train_split, test_split = make_dataset(seed)
                train_hash, train_file = _save_split(
                    train_split,
                    split_root / f"variable-seed-{seed}-train.json",
                )
                test_hash, test_file = _save_split(
                    test_split,
                    split_root / f"variable-seed-{seed}-test.json",
                )
                ordered_specs = (
                    specs if seed_index % 2 == 0 else list(reversed(specs))
                )
                run_conditions = {}
                for spec in ordered_specs:
                    name = str(spec["name"])
                    model = _new_model(spec, seed)
                    try:
                        run_conditions[name] = _measure_condition(
                            model,
                            train_split,
                            test_split,
                        )
                    except Exception as error:
                        run_conditions[name] = {
                            "status": "FAIL",
                            "error_type": type(error).__name__,
                            "error_message": str(error),
                            "condition": spec,
                        }
                        failures.append(
                            {
                                "seed": seed,
                                "condition": name,
                                "error_type": type(error).__name__,
                            }
                        )
                        break
                runs.append(
                    {
                        "seed": seed,
                        "train_sequences": int(train_split.tokens.shape[0]),
                        "test_sequences": int(test_split.tokens.shape[0]),
                        "train_valid_tokens": int(train_split.lengths.sum()),
                        "test_valid_tokens": int(test_split.lengths.sum()),
                        "split_sha256": {
                            "train": train_hash,
                            "test": test_hash,
                        },
                        "raw_split_files": {
                            "train": train_file,
                            "test": test_file,
                        },
                        "condition_order": [
                            str(spec["name"]) for spec in ordered_specs
                        ],
                        "conditions": run_conditions,
                    }
                )
            if failures:
                break
    finally:
        torch.set_num_threads(previous_threads)

    complete_conditions = all(
        name in cast(dict[str, dict[str, object]], run["conditions"])
        and cast(dict[str, dict[str, object]], run["conditions"])[name].get(
            "status"
        )
        == "PASS"
        for run in runs
        for name in names
    )
    status = (
        "PASS"
        if len(runs) == len(seeds) and complete_conditions and not failures
        else "FAIL"
    )
    if test_id == "TG-A01" and complete_conditions:
        for run in runs:
            conditions = cast(dict[str, dict[str, object]], run["conditions"])
            if (
                conditions["clock_on"]["parameter_count"]
                != conditions["clock_removed_zero_channel"]["parameter_count"]
            ):
                status = "FAIL"
                failures.append(
                    {
                        "seed": run["seed"],
                        "condition": "clock parameter-count invariant",
                        "error_type": "AssertionError",
                    }
                )
                break
    if test_id == "TG-A02" and complete_conditions:
        expected_readout_parameters: int | None = None
        for run in runs:
            conditions = cast(dict[str, dict[str, object]], run["conditions"])
            for name in names:
                item = conditions[name]
                expected_buffer_bytes = (
                    cast(int, item["core_feature_size"]) * 13 * 4
                )
                classifier_parameters = cast(
                    int, item["classifier_parameter_count"]
                )
                if expected_readout_parameters is None:
                    expected_readout_parameters = classifier_parameters
                if (
                    not item["readout_projection_registered_buffer"]
                    or not item["readout_projection_in_state_dict"]
                    or item["buffer_bytes"] != expected_buffer_bytes
                    or item["readout_input_dim"] != 13
                    or classifier_parameters != expected_readout_parameters
                ):
                    status = "FAIL"
                    failures.append(
                        {
                            "seed": run["seed"],
                            "condition": name,
                            "error_type": "ReadoutCapacityInvariantError",
                            "expected_projection_buffer_bytes": expected_buffer_bytes,
                        }
                    )
                    break
            if failures:
                break
    return {
        "test_id": test_id,
        "status": status,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "branch": "main",
        "working_tree_dirty_at_start": dirty_at_start,
        "command": [
            ".\\.venv\\Scripts\\python.exe",
            "-m",
            "experiments.synthetic.registered_ablations",
            *sys.argv[1:],
        ],
        "source_sha256": _source_hashes(),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "cuda_available_in_pytorch": torch.cuda.is_available(),
        "torch_num_threads": 1,
        "random_seeds": list(seeds),
        "dataset": {
            "rule": "class 1 iff token 1 occurs before token 2",
            "minimum_sequence_length": MIN_SEQUENCE_LENGTH,
            "maximum_sequence_length": MAX_SEQUENCE_LENGTH,
            "fixed_sequence_lengths": list(FIXED_LENGTHS)
            if test_id == "TG-A05"
            else None,
            "fixed_train_valid_token_budget": FIXED_TRAIN_TOKEN_BUDGET
            if test_id == "TG-A05"
            else None,
            "fixed_test_valid_token_budget": FIXED_TEST_TOKEN_BUDGET
            if test_id == "TG-A05"
            else None,
            "unique_reversal_pair_capacity_by_length": {
                str(length): length * (length - 1) * (2 ** (length - 3))
                for length in FIXED_LENGTHS
            }
            if test_id == "TG-A05"
            else None,
            "padding_token_id": PAD_TOKEN_ID,
            "distractor_token_ids": [3, 4],
            "split_policy": (
                "unique balanced reversal pairs, disjoint train/test pairs"
            ),
        },
        "training": {
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch_updates": UPDATES,
            "full_batch": True,
            "test_results_used_for_tuning": False,
        },
        "conditions": specs,
        "seed_protocol": (
            "post-result exploratory TG-A02 fixed-readout revision"
            if test_id == "TG-A02" and seed_override is not None
            else "initial preregistered seeds"
        ),
        "runs": runs,
        "summary": _summarize(runs, names),
        "failures": failures,
        "interpretation": (
            "PASS means the registered measurement completed with finite "
            "values and full evidence. It is not a minimum-quality or model "
            "superiority claim. CPU process RSS and saved-tensor accounting "
            "have the limited scopes stated per condition."
        ),
    }


def main() -> None:
    """Run one registered ablation and persist its machine-readable record."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--test-id", choices=TEST_IDS, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--seeds", type=int, nargs="+")
    args = parser.parse_args()
    output = (
        args.output
        or Path("results/test_gaps/ablations") / f"{args.test_id}.json"
    )
    seed_override = tuple(args.seeds) if args.seeds is not None else None
    result = run_test(args.test_id, output, seed_override)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
