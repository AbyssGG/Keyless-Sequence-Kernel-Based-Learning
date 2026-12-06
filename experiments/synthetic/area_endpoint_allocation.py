"""Compare equal-budget depth-two signature feature allocations."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import statistics
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict

import torch

from experiments.synthetic.selective_tensorsketch import (
    _full_level_count_sketch,
)
from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from kskbl import (
    LogSignatureCore,
    SelectiveTensorSketchCore,
    TruncatedSignatureCore,
)

PATH_DIMS = (2, 4, 8)
SKETCH_DIMS = (4, 8, 16, 32)
SEEDS = tuple(range(100, 130))
SEQUENCE_LENGTH = 6
TRAIN_PATHS = 512
TEST_PATHS = 2048
RIDGE_ALPHA = 1.0
SKETCH_SEED_OFFSET = 30000
T_CRITICAL_95_DF_29 = 2.045


@dataclass(frozen=True)
class Teacher:
    """Fixed unit directions for the symmetric and area target terms."""

    endpoint_direction: torch.Tensor
    area_direction: torch.Tensor


class ClassifierMetrics(TypedDict):
    """Metrics from one fixed-feature ridge classifier."""

    train_accuracy: float
    test_accuracy: float
    test_mean_squared_error: float


class ConditionResult(ClassifierMetrics):
    """Metrics and feature width for one representation."""

    feature_width: int


class ExperimentRun(TypedDict):
    """One paired teacher, dataset split, and feature-map comparison."""

    seed: int
    path_dim: int
    train_paths: int
    test_paths: int
    teacher_endpoint_direction: list[float]
    teacher_area_direction: list[float]
    test_positive_fraction: float
    majority_test_accuracy: float
    conditions: dict[str, ConditionResult]


@dataclass(frozen=True)
class PreparedPaths:
    """Input paths, labels, and reference features for one split."""

    increments: torch.Tensor
    labels: torch.Tensor
    signature_levels: tuple[torch.Tensor, ...]
    signature_features: torch.Tensor
    log_signature_features: torch.Tensor
    endpoint_features: torch.Tensor


def _make_teacher(seed: int, path_dim: int) -> Teacher:
    """Create paired unit teacher directions for one path dimension."""
    generator = torch.Generator(device="cpu").manual_seed(seed)
    endpoint_direction = torch.randn(path_dim, generator=generator)
    endpoint_direction /= torch.linalg.vector_norm(endpoint_direction)
    area_dim = path_dim * (path_dim - 1) // 2
    area_direction = torch.randn(area_dim, generator=generator)
    area_direction /= torch.linalg.vector_norm(area_direction)
    return Teacher(endpoint_direction, area_direction)


def _make_dataset(
    seed: int,
    path_count: int,
    path_dim: int,
    teacher: Teacher,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Generate Gaussian paths labeled by endpoint and path-area terms.

    Args:
        seed: Random seed for independent path increments.
        path_count: Number of paths to generate.
        path_dim: Number of coordinates per increment.
        teacher: Fixed teacher directions shared by paired splits.

    Returns:
        A tuple containing increments [path_count, length, path_dim] and
        labels [path_count] with values in {-1, 1}.
    """
    generator = torch.Generator(device="cpu").manual_seed(seed)
    increments = torch.randn(
        path_count,
        SEQUENCE_LENGTH,
        path_dim,
        generator=generator,
    )
    log_core = LogSignatureCore(path_dim)
    _, log_state = log_core(increments)
    endpoint = increments.sum(dim=1)
    endpoint_projection = endpoint @ teacher.endpoint_direction
    endpoint_term = (endpoint_projection.square() - SEQUENCE_LENGTH) / (
        2.0**0.5 * SEQUENCE_LENGTH
    )
    area_projection = log_state.second_level @ teacher.area_direction
    area_scale = (SEQUENCE_LENGTH * (SEQUENCE_LENGTH - 1) / 2.0) ** 0.5
    area_term = 2.0**0.5 * area_projection / area_scale
    labels = torch.where(
        endpoint_term + area_term >= 0,
        torch.ones(path_count),
        -torch.ones(path_count),
    )
    return increments, labels


def _standardize_features(
    train_features: torch.Tensor,
    test_features: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Standardize nonconstant features using training-set statistics."""
    means = train_features.mean(dim=0)
    scales = train_features.std(dim=0, unbiased=False).clamp_min(1e-8)
    means = means.clone()
    scales = scales.clone()
    means[0] = 0.0
    scales[0] = 1.0
    return (train_features - means) / scales, (test_features - means) / scales


def _fit_ridge_classifier(
    train_features: torch.Tensor,
    train_labels: torch.Tensor,
    test_features: torch.Tensor,
    test_labels: torch.Tensor,
) -> ClassifierMetrics:
    """Fit a standardized linear ridge classifier and evaluate both splits."""
    train_values, test_values = _standardize_features(
        train_features.to(torch.float64),
        test_features.to(torch.float64),
    )
    labels = train_labels.to(torch.float64)
    penalty = torch.eye(train_values.shape[1], dtype=torch.float64)
    penalty[0, 0] = 0.0
    weights = torch.linalg.solve(
        train_values.T @ train_values + RIDGE_ALPHA * penalty,
        train_values.T @ labels,
    )
    train_scores = train_values @ weights
    test_scores = test_values @ weights
    train_predictions = torch.where(train_scores >= 0, 1.0, -1.0)
    test_predictions = torch.where(test_scores >= 0, 1.0, -1.0)
    return {
        "train_accuracy": float((train_predictions == labels).float().mean()),
        "test_accuracy": float(
            (test_predictions == test_labels).float().mean()
        ),
        "test_mean_squared_error": float(
            (test_scores - test_labels.to(torch.float64)).square().mean()
        ),
    }


def _prepare_paths(
    seed: int,
    path_count: int,
    path_dim: int,
    teacher: Teacher,
) -> PreparedPaths:
    """Generate paths and compute their exact reference representations."""
    increments, labels = _make_dataset(seed, path_count, path_dim, teacher)
    signature_core = TruncatedSignatureCore(path_dim, depth=2)
    log_core = LogSignatureCore(path_dim)
    _, signature_state = signature_core(increments)
    _, log_state = log_core(increments)
    return PreparedPaths(
        increments=increments,
        labels=labels,
        signature_levels=signature_state.levels,
        signature_features=signature_core.features(signature_state),
        log_signature_features=log_core.features(log_state),
        endpoint_features=_endpoint_only_features(increments),
    )


def _endpoint_only_features(increments: torch.Tensor) -> torch.Tensor:
    """Return the exact symmetric signature component without path area."""
    endpoint = increments.sum(dim=1)
    symmetric = 0.5 * torch.einsum(
        "bi,bj->bij",
        endpoint,
        endpoint,
    ).flatten(start_dim=1)
    constant = endpoint.new_ones(endpoint.shape[0], 1)
    return torch.cat((constant, endpoint, symmetric), dim=-1)


def _condition_result(
    train_features: torch.Tensor,
    train_labels: torch.Tensor,
    test_features: torch.Tensor,
    test_labels: torch.Tensor,
) -> ConditionResult:
    """Fit and annotate a feature map's linear readout."""
    return {
        "feature_width": train_features.shape[-1],
        **_fit_ridge_classifier(
            train_features,
            train_labels,
            test_features,
            test_labels,
        ),
    }


def _evaluate_exact_conditions(
    train: PreparedPaths,
    test: PreparedPaths,
) -> dict[str, ConditionResult]:
    """Evaluate the three uncompressed diagnostic feature maps."""
    return {
        "exact_signature": _condition_result(
            train.signature_features,
            train.labels,
            test.signature_features,
            test.labels,
        ),
        "exact_symmetric_endpoint_only": _condition_result(
            train.endpoint_features,
            train.labels,
            test.endpoint_features,
            test.labels,
        ),
        "exact_log_signature": _condition_result(
            train.log_signature_features,
            train.labels,
            test.log_signature_features,
            test.labels,
        ),
    }


def _evaluate_sketch_conditions(
    train: PreparedPaths,
    test: PreparedPaths,
    path_dim: int,
    sketch_dim: int,
    seed: int,
) -> dict[str, ConditionResult]:
    """Evaluate matched-budget selective and whole-level sketch features."""
    area_width = path_dim * (path_dim - 1) // 2
    sketch_seed = seed + SKETCH_SEED_OFFSET + sketch_dim
    selective_core = SelectiveTensorSketchCore(
        path_dim,
        sketch_dim,
        sketch_seed,
    )
    train_selective, _ = selective_core(train.increments)
    test_selective, _ = selective_core(test.increments)
    full_sketch_width = area_width + sketch_dim
    train_full = _full_level_count_sketch(
        train.signature_levels,
        full_sketch_width,
        sketch_seed + 10000,
    )
    test_full = _full_level_count_sketch(
        test.signature_levels,
        full_sketch_width,
        sketch_seed + 10000,
    )
    return {
        f"selective_tensorsketch_r{sketch_dim}": _condition_result(
            train_selective[:, -1],
            train.labels,
            test_selective[:, -1],
            test.labels,
        ),
        f"whole_level_countsketch_r{full_sketch_width}": _condition_result(
            train_full,
            train.labels,
            test_full,
            test.labels,
        ),
    }


def _evaluate_seed(seed: int, path_dim: int) -> ExperimentRun:
    """Evaluate all feature maps on one paired teacher and data split."""
    teacher = _make_teacher(seed + 70000, path_dim)
    train = _prepare_paths(seed + 100000, TRAIN_PATHS, path_dim, teacher)
    test = _prepare_paths(seed + 200000, TEST_PATHS, path_dim, teacher)
    conditions = _evaluate_exact_conditions(train, test)
    for sketch_dim in SKETCH_DIMS:
        conditions.update(
            _evaluate_sketch_conditions(
                train,
                test,
                path_dim,
                sketch_dim,
                seed,
            )
        )
    positive_fraction = float((test.labels > 0).float().mean())
    majority_accuracy = max(positive_fraction, 1.0 - positive_fraction)
    return {
        "seed": seed,
        "path_dim": path_dim,
        "train_paths": TRAIN_PATHS,
        "test_paths": TEST_PATHS,
        "teacher_endpoint_direction": teacher.endpoint_direction.tolist(),
        "teacher_area_direction": teacher.area_direction.tolist(),
        "test_positive_fraction": positive_fraction,
        "majority_test_accuracy": majority_accuracy,
        "conditions": conditions,
    }


def _summarize_runs(
    runs: list[ExperimentRun],
) -> dict[str, object]:
    """Summarize conditions separately for each path dimension."""
    summaries: dict[str, object] = {}
    for path_dim in PATH_DIMS:
        dimension_runs = [run for run in runs if run["path_dim"] == path_dim]
        dimension_summaries = _summarize_conditions(dimension_runs)
        paired_comparisons = _summarize_paired_deltas(
            dimension_runs,
            path_dim,
        )
        summaries[str(path_dim)] = {
            "conditions": dimension_summaries,
            "paired_selective_minus_whole_level_accuracy": paired_comparisons,
        }
    return summaries


def _summarize_conditions(
    runs: list[ExperimentRun],
) -> dict[str, dict[str, float]]:
    """Compute test accuracy and error statistics for each feature map."""
    condition_names = runs[0]["conditions"].keys()
    summaries: dict[str, dict[str, float]] = {}
    for name in condition_names:
        metrics = [run["conditions"][name] for run in runs]
        accuracies = [item["test_accuracy"] for item in metrics]
        errors = [item["test_mean_squared_error"] for item in metrics]
        summaries[name] = {
            "mean_test_accuracy": statistics.mean(accuracies),
            "population_std_test_accuracy": statistics.pstdev(accuracies),
            "mean_test_mean_squared_error": statistics.mean(errors),
        }
    return summaries


def _summarize_paired_deltas(
    runs: list[ExperimentRun],
    path_dim: int,
) -> dict[str, dict[str, object]]:
    """Summarize selective minus whole-level accuracy by sketch budget."""
    area_width = path_dim * (path_dim - 1) // 2
    comparisons: dict[str, dict[str, object]] = {}
    for sketch_dim in SKETCH_DIMS:
        selective_name = f"selective_tensorsketch_r{sketch_dim}"
        full_name = f"whole_level_countsketch_r{area_width + sketch_dim}"
        differences = [
            run["conditions"][selective_name]["test_accuracy"]
            - run["conditions"][full_name]["test_accuracy"]
            for run in runs
        ]
        comparisons[str(sketch_dim)] = _paired_delta_summary(differences)
    return comparisons


def _paired_delta_summary(differences: list[float]) -> dict[str, object]:
    """Return the mean paired difference and a nominal 95% t interval."""
    mean_difference = statistics.mean(differences)
    if len(differences) >= 2:
        sample_std: float | None = statistics.stdev(differences)
        standard_error = sample_std / len(differences) ** 0.5
        # The fixed experiment uses 30 seeds, giving 29 degrees of freedom.
        interval_radius = T_CRITICAL_95_DF_29 * standard_error
        interval: list[float] | None = [
            mean_difference - interval_radius,
            mean_difference + interval_radius,
        ]
    else:
        sample_std = None
        interval = None
    return {
        "n_paired_seeds": len(differences),
        "mean_accuracy_delta": mean_difference,
        "sample_std_accuracy_delta": sample_std,
        "approximate_95pct_t_interval": interval,
    }


def _source_hashes() -> dict[str, str]:
    """Hash the core, comparator, and experiment sources for reproducibility."""
    root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("experiments/synthetic/selective_tensorsketch.py"),
        Path("experiments/synthetic/area_endpoint_allocation.py"),
    )
    return {
        str(path): hashlib.sha256((root / path).read_bytes()).hexdigest()
        for path in source_paths
    }


def _git_commit() -> str | None:
    """Return the repository revision when Git is available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def run_experiment() -> dict[str, object]:
    """Run the preregistered paired synthetic feature-allocation probe."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs = [
            _evaluate_seed(seed, path_dim)
            for path_dim in PATH_DIMS
            for seed in SEEDS
        ]
    finally:
        torch.set_num_threads(previous_threads)
    return {
        "experiment": "area_endpoint_allocation",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "working_tree_dirty": _working_tree_dirty(),
        "source_sha256": _source_hashes(),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "torch_num_threads": 1,
        "task": {
            "path_dims": list(PATH_DIMS),
            "sequence_length": SEQUENCE_LENGTH,
            "train_paths_per_seed": TRAIN_PATHS,
            "test_paths_per_seed": TEST_PATHS,
            "teacher": (
                "sign of standardized endpoint rank-one quadratic plus "
                "standardized log-signature area projection"
            ),
            "seeds": list(SEEDS),
        },
        "training": {
            "readout": "standardized linear ridge classifier",
            "ridge_alpha": RIDGE_ALPHA,
            "sketch_dims": list(SKETCH_DIMS),
            "sketch_seed_offset": SKETCH_SEED_OFFSET,
        },
        "summary_statistics": {
            "paired_interval": "nominal two-sided t interval with df=29",
            "multiple_comparison_adjustment": "none",
        },
        "runs": runs,
        "summary": _summarize_runs(runs),
        "scope": (
            "Controlled fixed-feature task aligned with both depth-two "
            "signature components. It does not establish broad sequence "
            "learning, runtime advantage, or originality."
        ),
    }


def main() -> None:
    """Run the experiment and write the result JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/area_endpoint_allocation.json"),
    )
    args = parser.parse_args()
    result = run_experiment()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
