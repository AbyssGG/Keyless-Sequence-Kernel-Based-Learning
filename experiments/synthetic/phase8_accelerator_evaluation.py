"""Repeat the Phase 8 comparison on a CUDA device."""

from __future__ import annotations

import argparse
import json
import math
import platform
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.phase8_comparative_evaluation import (
    LATENCY_BATCH_SIZES,
    LATENCY_REPEATS,
    LATENCY_WARMUP_RUNS,
    RUN_SEEDS,
    _make_models,
)
from experiments.synthetic.run_artifacts import (
    git_metadata,
    source_hashes,
    write_json,
)
from experiments.synthetic.sequence_order import _hardware_metadata
from experiments.synthetic.variable_length_order import (
    EPOCHS,
    LEARNING_RATE,
    MAX_SEQUENCE_LENGTH,
    SequenceSplit,
    make_dataset,
)


def _synchronize() -> None:
    """Wait for queued CUDA work to finish."""
    torch.cuda.synchronize()


def _to_device(split: SequenceSplit) -> SequenceSplit:
    """Copy one dataset split to CUDA."""
    return SequenceSplit(
        tokens=split.tokens.cuda(),
        labels=split.labels.cuda(),
        lengths=split.lengths.cuda(),
    )


def _evaluate(
    model: nn.Module,
    split: SequenceSplit,
) -> tuple[float, float]:
    """Return cross-entropy and accuracy for one split."""
    with torch.inference_mode():
        logits = cast(torch.Tensor, model(split.tokens, split.lengths))
        loss = nn.functional.cross_entropy(logits, split.labels)
        accuracy = (logits.argmax(dim=-1) == split.labels).float().mean()
    return float(loss), float(accuracy)


def _fit(
    model: nn.Module,
    train_split: SequenceSplit,
) -> dict[str, float | int]:
    """Train for the shared fixed epoch budget and measure peak memory."""
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    baseline_bytes = torch.cuda.memory_allocated()
    torch.cuda.reset_peak_memory_stats()
    initial_loss = 0.0
    _synchronize()
    start_time = time.perf_counter()
    for epoch in range(EPOCHS):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = cast(
            torch.Tensor,
            model(train_split.tokens, train_split.lengths),
        )
        loss = loss_function(logits, train_split.labels)
        if epoch == 0:
            initial_loss = float(loss.detach())
        loss.backward()
        optimizer.step()
    _synchronize()
    training_seconds = time.perf_counter() - start_time
    return {
        "initial_train_loss": initial_loss,
        "training_seconds": training_seconds,
        "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
        "peak_increment_bytes": (
            torch.cuda.max_memory_allocated() - baseline_bytes
        ),
    }


def _measure_latency(
    model: nn.Module,
    tokens: torch.Tensor,
    lengths: torch.Tensor,
    seed: int,
) -> list[dict[str, object]]:
    """Measure complete sequence-classifier forward latency on CUDA."""
    records = []
    for batch_size in LATENCY_BATCH_SIZES:
        batch_tokens = tokens[:batch_size]
        batch_lengths = lengths[:batch_size]
        with torch.inference_mode():
            for _ in range(LATENCY_WARMUP_RUNS):
                model(batch_tokens, batch_lengths)
            _synchronize()
            samples_ms = []
            for _ in range(LATENCY_REPEATS):
                _synchronize()
                start_time = time.perf_counter()
                model(batch_tokens, batch_lengths)
                _synchronize()
                samples_ms.append((time.perf_counter() - start_time) * 1000.0)
        ordered = sorted(samples_ms)
        median_ms = statistics.median(ordered)
        p95_ms = ordered[math.ceil(0.95 * len(ordered)) - 1]
        median_seconds = median_ms / 1000.0
        records.append(
            {
                "seed": seed,
                "batch_size": batch_size,
                "padded_length": int(batch_tokens.shape[1]),
                "median_ms": median_ms,
                "p95_ms": p95_ms,
                "sequences_per_second": batch_size / median_seconds,
                "valid_tokens_per_second": (
                    int(batch_lengths.sum()) / median_seconds
                ),
                "samples_ms": samples_ms,
            }
        )
    return records


def _model_storage_metrics(model: nn.Module) -> dict[str, int]:
    """Count model parameters and persistent buffers."""
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    parameter_bytes = sum(
        parameter.numel() * parameter.element_size()
        for parameter in model.parameters()
    )
    buffer_bytes = sum(
        buffer.numel() * buffer.element_size() for buffer in model.buffers()
    )
    return {
        "parameter_count": parameter_count,
        "parameter_bytes": parameter_bytes,
        "buffer_bytes": buffer_bytes,
        "parameter_and_buffer_bytes": parameter_bytes + buffer_bytes,
    }


def _training_throughput_metrics(
    train_split: SequenceSplit,
    training_seconds: float,
) -> dict[str, float]:
    """Compute observed sequence and valid-token training throughput."""
    train_sequences = int(train_split.tokens.shape[0])
    train_valid_tokens = int(train_split.lengths.sum())
    return {
        "train_sequences_per_second": (
            train_sequences * EPOCHS / training_seconds
        ),
        "train_valid_tokens_per_second": (
            train_valid_tokens * EPOCHS / training_seconds
        ),
    }


def _evaluate_model(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
) -> dict[str, object]:
    """Train one model and collect quality, throughput, and memory metrics."""
    train_metrics = _fit(model, train_split)
    model.eval()
    train_loss, train_accuracy = _evaluate(model, train_split)
    test_loss, test_accuracy = _evaluate(model, test_split)
    training_seconds = float(train_metrics["training_seconds"])
    return {
        **train_metrics,
        "final_train_loss": train_loss,
        "test_loss": test_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        **_model_storage_metrics(model),
        **_training_throughput_metrics(train_split, training_seconds),
        "inference_state_bytes": 0,
    }


def _run_seed(seed: int) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Run all model conditions for one fixed train/test split."""
    train_cpu, test_cpu = make_dataset(seed)
    train_split = _to_device(train_cpu)
    test_split = _to_device(test_cpu)
    conditions: dict[str, dict[str, object]] = {}
    latency_records: list[dict[str, object]] = []
    for condition, cpu_model in _make_models(seed).items():
        model = cpu_model.cuda()
        conditions[condition] = _evaluate_model(
            model,
            train_split,
            test_split,
        )
        for item in _measure_latency(
            model,
            test_split.tokens,
            test_split.lengths,
            seed,
        ):
            latency_records.append({"condition": condition, **item})
        del model
        torch.cuda.empty_cache()
    run_record = {
        "seed": seed,
        "train_sequences": int(train_split.tokens.shape[0]),
        "test_sequences": int(test_split.tokens.shape[0]),
        "train_valid_tokens": int(train_split.lengths.sum()),
        "test_valid_tokens": int(test_split.lengths.sum()),
        "conditions": conditions,
    }
    return run_record, latency_records


def run_experiment() -> dict[str, object]:
    """Run the matched data and update-count comparison on CUDA."""
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available.")

    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    run_records: list[dict[str, object]] = []
    latency_records: list[dict[str, object]] = []
    try:
        for seed in RUN_SEEDS:
            run_record, seed_latency = _run_seed(seed)
            run_records.append(run_record)
            latency_records.extend(seed_latency)
    finally:
        torch.set_num_threads(previous_threads)

    source_paths = (
        Path(__file__),
        Path("experiments/synthetic/phase8_comparative_evaluation.py"),
        Path("experiments/synthetic/variable_length_order.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
    )
    revision, dirty = git_metadata()
    return {
        "experiment": "phase8_variable_length_order_cuda_comparison",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": revision,
        "working_tree_dirty": dirty,
        "source_sha256": source_hashes(source_paths),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "cuda_runtime": torch.version.cuda,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": {
            "name": torch.cuda.get_device_name(0),
            "compute_capability": list(torch.cuda.get_device_capability(0)),
            "total_memory_bytes": torch.cuda.get_device_properties(
                0
            ).total_memory,
        },
        "task": {
            "description": "Binary variable-length A-before-B order task.",
            "minimum_sequence_length": 8,
            "maximum_sequence_length": MAX_SEQUENCE_LENGTH,
            "train_pairs_per_seed": 1024,
            "test_pairs_per_seed": 512,
            "disjoint_reversal_pairs": True,
            "count_only_accuracy": 0.5,
        },
        "training_protocol": {
            "seeds": list(RUN_SEEDS),
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "same_splits_and_updates_for_all_conditions": True,
            "parameter_matching": "approximate; 31 to 52 parameters",
            "dtype": "float32",
            "compiler": "eager",
        },
        "latency_protocol": {
            "scope": "complete padded-sequence classifier forward",
            "batch_sizes": list(LATENCY_BATCH_SIZES),
            "padded_length": MAX_SEQUENCE_LENGTH,
            "warmup_runs": LATENCY_WARMUP_RUNS,
            "measurement_repeats": LATENCY_REPEATS,
            "synchronize_before_and_after_each_sample": True,
            "records": latency_records,
        },
        "limitations": [
            "This repeats one simple synthetic task on one CUDA GPU.",
            "The six models have similar parameter counts, not equal FLOPs.",
            "The Transformer and GRU are compact controls, not tuned SOTA "
            "baselines.",
            "No Mamba/RWKV result is included; their implementations are not "
            "configured in this Windows environment.",
            "Inference cache, prefill/decode, energy, and measured FLOPs are "
            "not applicable or not measured for these classifiers.",
        ],
        "runs": run_records,
    }


def main() -> None:
    """Run the CUDA comparison and write its raw JSON record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/phase8_cuda_evaluation.json"),
    )
    args = parser.parse_args()
    result = run_experiment()
    write_json(args.output, result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
