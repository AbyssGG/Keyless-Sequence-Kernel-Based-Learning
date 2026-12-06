"""Measure learning and CPU latency for recurrent signature TensorSketch."""

from __future__ import annotations

import argparse
import statistics
import time
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.associative_recall_one_hot import (
    PATH_DIM,
    RUN_SEEDS,
    ConditionMetrics,
    ReadoutData,
    RunRecord,
    _extract_split_features,
    _fit_readout_condition,
    _make_models,
    _make_run_record,
    _runtime_metadata,
    _single_cpu_thread,
    _summarize_runs,
    _write_result,
    make_dataset,
)
from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from experiments.synthetic.signature_level3_countsketch import ReadoutOnly
from kskbl.core import TruncatedSignatureCore

SKETCH_DIMS = (32, 64, 128, 256, 512)
SKETCH_SEED_OFFSET = 200000
LATENCY_BATCH_SIZES = (1, 8)
LATENCY_LENGTHS = (16, 64)
LATENCY_REPEATS = 25
LATENCY_WARMUPS = 5
SCALING_PATH_DIMS = (16, 24, 32)
SCALING_SKETCH_DIMS = (128, 512)
SCALING_BATCH_SIZE = 1
SCALING_SEQUENCE_LENGTH = 64


def _recursive_features(
    feature_model: nn.Module,
    tokens: torch.Tensor,
    sketch_dim: int,
    seed: int,
) -> torch.Tensor:
    """Compute final-prefix features without constructing dense level three."""
    embedding = cast(nn.Embedding, feature_model.get_submodule("embedding"))
    core = RecursiveSignature3TensorSketch(PATH_DIM, sketch_dim, seed)
    with torch.no_grad():
        increments = embedding(tokens)
        prefix_features, _ = cast(
            tuple[torch.Tensor, object],
            core(increments),
        )
    return prefix_features[:, -1]


def _fit_readout(
    features: torch.Tensor,
    labels: torch.Tensor,
    test_features: torch.Tensor,
    test_labels: torch.Tensor,
    seed: int,
) -> ConditionMetrics:
    """Fit a linear classifier on one frozen feature representation."""
    model = ReadoutOnly(features.shape[-1])
    return _fit_readout_condition(
        model,
        ReadoutData(
            train_features=features,
            train_labels=labels,
            test_features=test_features,
            test_labels=test_labels,
        ),
        seed,
    )


def _run_learning_experiment() -> tuple[list[RunRecord], dict[str, object]]:
    """Compare fixed TensorSketch states with the dense signature baseline."""
    runs: list[RunRecord] = []
    for seed in RUN_SEEDS:
        train_split, test_split = make_dataset(seed)
        feature_model = _make_models(seed)["signature_d3"]
        dense_train, dense_test = _extract_split_features(
            feature_model,
            train_split,
            test_split,
        )
        dense_metrics = _fit_readout_condition(
            feature_model,
            ReadoutData(
                train_features=dense_train,
                train_labels=train_split.labels,
                test_features=dense_test,
                test_labels=test_split.labels,
            ),
            seed,
        )
        conditions: dict[str, ConditionMetrics] = {
            "signature_d3_exact": dense_metrics
        }
        for sketch_dim in SKETCH_DIMS:
            sketch_seed = seed + SKETCH_SEED_OFFSET + sketch_dim
            train_features = _recursive_features(
                feature_model,
                train_split.tokens,
                sketch_dim,
                sketch_seed,
            )
            test_features = _recursive_features(
                feature_model,
                test_split.tokens,
                sketch_dim,
                sketch_seed,
            )
            conditions[f"recursive_tensorsketch_{sketch_dim}"] = _fit_readout(
                train_features,
                train_split.labels,
                test_features,
                test_split.labels,
                seed,
            )

        runs.append(_make_run_record(seed, train_split, test_split, conditions))

    state_widths = {
        "dense": 1 + PATH_DIM + PATH_DIM**2 + PATH_DIM**3,
        **{
            f"recursive_tensorsketch_{sketch_dim}": (
                1 + PATH_DIM + PATH_DIM**2 + sketch_dim
            )
            for sketch_dim in SKETCH_DIMS
        },
    }
    result: dict[str, object] = {
        "runs": runs,
        "summary": _summarize_runs(runs),
        "state_width_coordinates_per_sequence": state_widths,
        "state_width_reduction_fraction": {
            name: 1.0 - width / state_widths["dense"]
            for name, width in state_widths.items()
            if name != "dense"
        },
    }
    return runs, result


def _measure_latency(
    core: nn.Module,
    inputs: torch.Tensor,
) -> dict[str, float]:
    """Return median and range for a CPU core forward pass."""
    for _ in range(LATENCY_WARMUPS):
        core(inputs)

    elapsed_ms = []
    for _ in range(LATENCY_REPEATS):
        start = time.perf_counter()
        core(inputs)
        elapsed_ms.append((time.perf_counter() - start) * 1000.0)
    return {
        "median_ms": statistics.median(elapsed_ms),
        "minimum_ms": min(elapsed_ms),
        "maximum_ms": max(elapsed_ms),
    }


def _run_latency_benchmark() -> list[dict[str, object]]:
    """Measure isolated full-sequence CPU feature extraction."""
    records = []
    for batch_size in LATENCY_BATCH_SIZES:
        for length in LATENCY_LENGTHS:
            inputs = torch.randn(batch_size, length, PATH_DIM)
            dense_core = TruncatedSignatureCore(PATH_DIM, depth=3)
            with torch.no_grad():
                dense_measurement = _measure_latency(
                    dense_core,
                    inputs,
                )
            records.append(
                {
                    "method": "dense_signature_d3",
                    "path_dim": PATH_DIM,
                    "batch_size": batch_size,
                    "sequence_length": length,
                    "state_coordinates": (
                        1 + PATH_DIM + PATH_DIM**2 + PATH_DIM**3
                    ),
                    **dense_measurement,
                }
            )

            for sketch_dim in SKETCH_DIMS:
                compressed_core = RecursiveSignature3TensorSketch(
                    PATH_DIM,
                    sketch_dim,
                    seed=SKETCH_SEED_OFFSET + sketch_dim,
                )
                with torch.no_grad():
                    measurement = _measure_latency(
                        compressed_core,
                        inputs,
                    )
                records.append(
                    {
                        "method": f"recursive_tensorsketch_{sketch_dim}",
                        "path_dim": PATH_DIM,
                        "batch_size": batch_size,
                        "sequence_length": length,
                        "state_coordinates": (
                            1 + PATH_DIM + PATH_DIM**2 + sketch_dim
                        ),
                        **measurement,
                    }
                )

    for path_dim in SCALING_PATH_DIMS:
        inputs = torch.randn(
            SCALING_BATCH_SIZE,
            SCALING_SEQUENCE_LENGTH,
            path_dim,
        )
        dense_core = TruncatedSignatureCore(path_dim, depth=3)
        with torch.no_grad():
            dense_measurement = _measure_latency(dense_core, inputs)
        records.append(
            {
                "method": "dense_signature_d3",
                "path_dim": path_dim,
                "batch_size": SCALING_BATCH_SIZE,
                "sequence_length": SCALING_SEQUENCE_LENGTH,
                "state_coordinates": 1 + path_dim + path_dim**2 + path_dim**3,
                **dense_measurement,
            }
        )

        for sketch_dim in SCALING_SKETCH_DIMS:
            compressed_core = RecursiveSignature3TensorSketch(
                path_dim,
                sketch_dim,
                seed=SKETCH_SEED_OFFSET + path_dim + sketch_dim,
            )
            with torch.no_grad():
                measurement = _measure_latency(compressed_core, inputs)
            records.append(
                {
                    "method": f"recursive_tensorsketch_{sketch_dim}",
                    "path_dim": path_dim,
                    "batch_size": SCALING_BATCH_SIZE,
                    "sequence_length": SCALING_SEQUENCE_LENGTH,
                    "state_coordinates": (
                        1 + path_dim + path_dim**2 + sketch_dim
                    ),
                    **measurement,
                }
            )
    return records


def run_experiment() -> dict[str, object]:
    """Run the paired learning check and CPU forward benchmark."""
    with _single_cpu_thread():
        _, learning = _run_learning_experiment()
        latency = _run_latency_benchmark()

    return {
        "experiment": "recursive_signature3_tensorsketch",
        **_runtime_metadata(
            (
                Path(
                    "experiments/synthetic/"
                    "recursive_signature3_tensorsketch.py"
                ),
                Path(
                    "experiments/synthetic/"
                    "recursive_signature3_tensorsketch_benchmark.py"
                ),
            )
        ),
        "prior_art_status": (
            "Attributed adaptation. KSig already defines recursive "
            "TensorSketch signature features; no novelty claim is made."
        ),
        "learning_protocol": {
            "task": "fixed-one-hot associative recall",
            "data_source": "locally generated deterministic mappings",
            "seeds": list(RUN_SEEDS),
            "readout": "full-batch linear classifier with Adam",
            "paired_initialization": True,
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
            "conditions": learning,
        },
        "latency_protocol": {
            "device": "CPU",
            "torch_num_threads": 1,
            "batch_sizes": list(LATENCY_BATCH_SIZES),
            "sequence_lengths": list(LATENCY_LENGTHS),
            "additional_path_dimensions": list(SCALING_PATH_DIMS),
            "scaling_sketch_dimensions": list(SCALING_SKETCH_DIMS),
            "scaling_batch_size": SCALING_BATCH_SIZE,
            "scaling_sequence_length": SCALING_SEQUENCE_LENGTH,
            "warmup_runs": LATENCY_WARMUPS,
            "measurement_repeats": LATENCY_REPEATS,
            "measured_scope": (
                "isolated full-sequence feature-core forward pass; excludes "
                "readout, optimizer, data loading, and compilation"
            ),
            "measurements": latency,
        },
        "interpretation_limits": [
            "Three mapping splits provide limited synthetic task evidence.",
            "State coordinate counts do not measure allocated bytes.",
            "CPU timings are local to the recorded machine and software.",
            "No training-memory, accelerator, energy, or end-to-end model "
            "measurement is included.",
        ],
    }


def main() -> None:
    """Run the benchmark and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/recursive_signature3_tensorsketch.json"),
    )
    args = parser.parse_args()
    _write_result(args.output, run_experiment())


if __name__ == "__main__":
    main()
