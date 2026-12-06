"""Evaluate selective TensorSketch kernel error and feature capacity."""

from __future__ import annotations

# Paired feature probes intentionally repeat a small shared training loop.
# pylint: disable=duplicate-code

import argparse
import hashlib
import json
import math
import platform
import statistics
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict, cast

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from kskbl import (
    LogSignatureCore,
    SelectiveTensorSketchCore,
    TruncatedSignatureCore,
)

PATH_DIM = 8
SKETCH_DIM = 16
KERNEL_PATH_COUNT = 32
KERNEL_SEQUENCE_LENGTH = 6
KERNEL_PATH_DIMS = (2, 4, 8)
KERNEL_SEEDS = tuple(range(1000, 1040))
SKETCH_BUDGETS = (2, 4, 8, 16, 32, 64)
LEARNING_SEEDS = tuple(range(20))
EPOCHS = 301
LEARNING_RATE = 0.03
ANTISYMMETRIC_WIDTH = PATH_DIM * (PATH_DIM - 1) // 2
FULL_SKETCH_DIM = ANTISYMMETRIC_WIDTH + SKETCH_DIM


class KernelSketchMetrics(TypedDict):
    """Per-condition approximation statistics over fixed random maps."""

    selective_kernel_rmse_mean: float
    selective_kernel_rmse_population_std: float
    selective_kernel_variance_bound_rmse: float
    selective_kernel_rmse_rms_across_maps: float
    full_level_sketch_kernel_rmse_mean: float
    full_level_sketch_kernel_rmse_population_std: float
    selective_min_gram_eigenvalue: float
    full_level_sketch_min_gram_eigenvalue: float
    selective_kernel_rmse_by_seed: list[float]
    full_level_sketch_kernel_rmse_by_seed: list[float]
    full_level_sketch_expected_rmse: float
    full_level_sketch_rmse_rms_across_maps: float


@dataclass(frozen=True)
class KernelSketchContext:
    """Shared fixed-input data for one kernel approximation condition."""

    increments: torch.Tensor
    signature_levels: tuple[torch.Tensor, ...]
    exact_gram: torch.Tensor
    exact_gram_rms: float
    path_dim: int


@dataclass(frozen=True)
class KernelDimensionSetup:
    """Reference features and sketch context for one path dimension."""

    context: KernelSketchContext
    log_signature_features: torch.Tensor
    exact_signature_feature_width: int
    log_signature_feature_width: int


def _full_level_count_sketch(
    state: tuple[torch.Tensor, ...],
    sketch_dim: int,
    seed: int,
) -> torch.Tensor:
    """CountSketch the exact second signature level into a fixed width."""
    second_level = state[2]
    generator = torch.Generator(device="cpu").manual_seed(seed)
    hash_indices = torch.randint(
        sketch_dim,
        (second_level.shape[1],),
        generator=generator,
    ).to(device=second_level.device)
    signs = torch.randint(
        0,
        2,
        (second_level.shape[1],),
        generator=generator,
    ).to(device=second_level.device, dtype=second_level.dtype)
    signs = signs * 2 - 1
    sketch = second_level.new_zeros(
        second_level.shape[0],
        sketch_dim,
    ).scatter_add(
        1,
        hash_indices.expand(second_level.shape[0], -1),
        second_level * signs,
    )
    constant = second_level.new_ones(second_level.shape[0], 1)
    return torch.cat((constant, state[1], sketch), dim=-1)


def _reference_kernel_features(
    increments: torch.Tensor,
    path_dim: int,
) -> tuple[
    torch.Tensor,
    torch.Tensor,
    tuple[torch.Tensor, ...],
    int,
    int,
]:
    """Return exact and log-signature prefix features for fixed paths."""
    signature_core = TruncatedSignatureCore(path_dim, depth=2)
    log_core = LogSignatureCore(path_dim)
    exact_prefix, signature_state = signature_core(increments)
    log_prefix, _ = log_core(increments)
    return (
        exact_prefix[:, -1],
        log_prefix[:, -1],
        signature_state.levels,
        signature_core.feature_size,
        log_core.feature_size,
    )


def _kernel_sketch_errors(
    context: KernelSketchContext,
    sketch_dim: int,
) -> KernelSketchMetrics:
    """Measure both equal-width compressed kernels on fixed paths."""
    selective_variance_bound_rmse = _tensorsketch_variance_bound_gram_rmse(
        context.signature_levels[1],
        sketch_dim,
    )
    full_expected_rmse = _countsketch_expected_gram_rmse(
        context.signature_levels[2],
        context.path_dim * (context.path_dim - 1) // 2 + sketch_dim,
    )
    map_results = [
        _kernel_sketch_map_errors(
            context,
            sketch_dim,
            seed,
        )
        for seed in KERNEL_SEEDS
    ]
    selective_errors = [result[0] for result in map_results]
    selective_min_eigenvalues = [result[1] for result in map_results]
    full_errors = [result[2] for result in map_results]
    full_min_eigenvalues = [result[3] for result in map_results]

    return {
        "selective_kernel_rmse_mean": statistics.mean(selective_errors),
        "selective_kernel_rmse_population_std": statistics.pstdev(
            selective_errors
        ),
        "selective_kernel_variance_bound_rmse": selective_variance_bound_rmse,
        "selective_kernel_rmse_rms_across_maps": math.sqrt(
            statistics.mean(error**2 for error in selective_errors)
        ),
        "full_level_sketch_kernel_rmse_mean": statistics.mean(full_errors),
        "full_level_sketch_kernel_rmse_population_std": statistics.pstdev(
            full_errors
        ),
        "selective_min_gram_eigenvalue": min(selective_min_eigenvalues),
        "full_level_sketch_min_gram_eigenvalue": min(full_min_eigenvalues),
        "selective_kernel_rmse_by_seed": selective_errors,
        "full_level_sketch_kernel_rmse_by_seed": full_errors,
        "full_level_sketch_expected_rmse": full_expected_rmse,
        "full_level_sketch_rmse_rms_across_maps": math.sqrt(
            statistics.mean(error**2 for error in full_errors)
        ),
    }


def _kernel_sketch_map_errors(
    context: KernelSketchContext,
    sketch_dim: int,
    seed: int,
) -> tuple[float, float, float, float]:
    """Measure both kernel errors and PSD diagnostics for one map seed."""
    selective_core = SelectiveTensorSketchCore(
        context.path_dim,
        sketch_dim,
        seed,
    )
    selective_prefix, _ = selective_core(context.increments)
    selective_features = selective_prefix[:, -1]
    full_features = _full_level_count_sketch(
        context.signature_levels,
        context.path_dim * (context.path_dim - 1) // 2 + sketch_dim,
        seed + 30000,
    )
    return (
        _gram_rmse(selective_features, context.exact_gram),
        float(
            torch.linalg.eigvalsh(
                selective_features @ selective_features.T
            ).min()
        ),
        _gram_rmse(full_features, context.exact_gram),
        float(torch.linalg.eigvalsh(full_features @ full_features.T).min()),
    )


def _countsketch_expected_gram_rmse(
    vectors: torch.Tensor,
    sketch_dim: int,
) -> float:
    """Compute the exact CountSketch RMS error from its variance identity.

    For independent uniform hashes and Rademacher signs, one vector pair has
    kernel-estimator variance
    ``sum((x_i*y_j + x_j*y_i)**2 for i < j) / sketch_dim``.
    """
    pair_count = vectors.shape[0]
    coordinate_count = vectors.shape[1]
    expected_squared_errors = vectors.new_zeros(pair_count, pair_count)
    for left_index in range(coordinate_count):
        for right_index in range(left_index + 1, coordinate_count):
            cross_terms = vectors[:, left_index].unsqueeze(1) * vectors[
                :, right_index
            ].unsqueeze(0) + vectors[:, right_index].unsqueeze(1) * vectors[
                :, left_index
            ].unsqueeze(
                0
            )
            expected_squared_errors.add_(cross_terms.square() / sketch_dim)
    return float(expected_squared_errors.mean().sqrt())


def _tensorsketch_variance_bound_gram_rmse(
    first_levels: torch.Tensor,
    sketch_dim: int,
) -> float:
    """Compute a fixed-input RMS upper bound from TensorSketch theory.

    Pham and Pagh's TensorSketch variance bound for degree two is scaled by
    one sixteenth because E2 scales each feature vector by one half.
    """
    values = first_levels.to(torch.float64)
    squared_norms = values.square().sum(dim=-1)
    exact_dot_products = values @ values.T
    variance_bounds = (
        squared_norms[:, None].square() * squared_norms[None, :].square()
        + exact_dot_products.pow(4)
    ) / (16 * sketch_dim)
    return float(variance_bounds.mean().sqrt())


def _kernel_error_for_dimension(
    path_seed: int,
    path_dim: int,
) -> dict[str, object]:
    """Compare finite-map Gram errors for one path dimension."""
    setup = _kernel_dimension_setup(path_seed, path_dim)
    context = setup.context
    budget_results = _equal_budget_sweep(context)
    log_kernel_rmse = _gram_rmse(
        setup.log_signature_features,
        context.exact_gram,
    )
    antisymmetric_width = path_dim * (path_dim - 1) // 2
    metrics = _kernel_sketch_errors(context, SKETCH_DIM)
    results: dict[str, object] = {
        **metrics,
        "path_count": KERNEL_PATH_COUNT,
        "path_seed": path_seed,
        "sequence_length": KERNEL_SEQUENCE_LENGTH,
        "path_dim": path_dim,
        "kernel_sketch_seeds": list(KERNEL_SEEDS),
        "exact_signature_feature_width": setup.exact_signature_feature_width,
        "log_signature_feature_width": setup.log_signature_feature_width,
        "selective_feature_width": (
            1 + path_dim + antisymmetric_width + SKETCH_DIM
        ),
        "full_level_sketch_feature_width": (
            1 + path_dim + antisymmetric_width + SKETCH_DIM
        ),
        "log_signature_kernel_rmse": log_kernel_rmse,
        "exact_kernel_gram_rms": context.exact_gram_rms,
        "selective_kernel_relative_rmse_mean": (
            metrics["selective_kernel_rmse_mean"] / context.exact_gram_rms
        ),
        "full_level_sketch_kernel_relative_rmse_mean": (
            metrics["full_level_sketch_kernel_rmse_mean"]
            / context.exact_gram_rms
        ),
        "log_signature_kernel_relative_rmse": (
            log_kernel_rmse / context.exact_gram_rms
        ),
        "equal_feature_budget_sweep": budget_results,
    }
    return results


def _kernel_dimension_setup(
    path_seed: int,
    path_dim: int,
) -> KernelDimensionSetup:
    """Build exact and log-signature references for one path sample."""
    generator = torch.Generator(device="cpu").manual_seed(path_seed)
    increments = torch.randn(
        KERNEL_PATH_COUNT,
        KERNEL_SEQUENCE_LENGTH,
        path_dim,
        generator=generator,
    )
    (
        exact_features,
        log_features,
        signature_levels,
        exact_feature_width,
        log_feature_width,
    ) = _reference_kernel_features(increments, path_dim)
    exact_gram = exact_features @ exact_features.T
    return KernelDimensionSetup(
        context=KernelSketchContext(
            increments=increments,
            signature_levels=signature_levels,
            exact_gram=exact_gram,
            exact_gram_rms=float(exact_gram.square().mean().sqrt()),
            path_dim=path_dim,
        ),
        log_signature_features=log_features,
        exact_signature_feature_width=exact_feature_width,
        log_signature_feature_width=log_feature_width,
    )


def _equal_budget_sweep(
    context: KernelSketchContext,
) -> list[dict[str, object]]:
    """Compare the two sketch allocations at each requested feature width."""
    return [
        _equal_budget_metrics(
            context,
            sketch_dim,
        )
        for sketch_dim in SKETCH_BUDGETS
    ]


def _equal_budget_metrics(
    context: KernelSketchContext,
    sketch_dim: int,
) -> dict[str, object]:
    """Return approximation errors for one matched feature budget."""
    metrics = _kernel_sketch_errors(context, sketch_dim)
    antisymmetric_width = context.path_dim * (context.path_dim - 1) // 2
    return {
        **metrics,
        "symmetric_sketch_width": sketch_dim,
        "feature_width": (
            1 + context.path_dim + antisymmetric_width + sketch_dim
        ),
        "selective_relative_rmse_mean": (
            metrics["selective_kernel_rmse_mean"] / context.exact_gram_rms
        ),
        "full_level_relative_rmse_mean": (
            metrics["full_level_sketch_kernel_rmse_mean"]
            / context.exact_gram_rms
        ),
        "full_level_variance_relative_rmse": (
            metrics["full_level_sketch_expected_rmse"] / context.exact_gram_rms
        ),
        "selective_variance_bound_relative_rmse": (
            metrics["selective_kernel_variance_bound_rmse"]
            / context.exact_gram_rms
        ),
    }


def _kernel_error_experiment(path_seed: int) -> dict[str, object]:
    """Compare approximation budgets at three path dimensions."""
    dimension_results = [
        _kernel_error_for_dimension(path_seed, path_dim)
        for path_dim in KERNEL_PATH_DIMS
    ]
    primary_result = next(
        result for result in dimension_results if result["path_dim"] == PATH_DIM
    )
    primary_result["dimension_sweep"] = [
        {
            "path_dim": result["path_dim"],
            "exact_kernel_gram_rms": result["exact_kernel_gram_rms"],
            "equal_feature_budget_sweep": result["equal_feature_budget_sweep"],
        }
        for result in dimension_results
    ]
    return primary_result


def _quadratic_order_dataset() -> tuple[torch.Tensor, torch.Tensor]:
    """Create paths labeled by the sign of a two-coordinate product."""
    values = (-2.0, -1.0, 1.0, 2.0)
    increments = []
    labels = []
    for first_value in values:
        for second_value in values:
            increment = torch.zeros(PATH_DIM)
            increment[0] = first_value
            increment[1] = second_value
            increments.append(increment)
            labels.append(int(first_value * second_value > 0))
    return torch.stack(increments).unsqueeze(1), torch.tensor(labels)


def _stratified_split(
    labels: torch.Tensor,
    seed: int,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Return the same-sized train/test split from each class."""
    generator = torch.Generator(device="cpu").manual_seed(seed)
    train_indices = []
    test_indices = []
    for label in (0, 1):
        indices = torch.where(labels == label)[0]
        order = torch.randperm(len(indices), generator=generator)
        train_indices.extend(indices[order[:6]].tolist())
        test_indices.extend(indices[order[6:]].tolist())
    return torch.tensor(train_indices), torch.tensor(test_indices)


def _train_readout(
    features: torch.Tensor,
    labels: torch.Tensor,
    train_indices: torch.Tensor,
    test_indices: torch.Tensor,
    seed: int,
) -> dict[str, float | int]:
    """Fit a linear classifier to one fixed feature map."""
    torch.manual_seed(seed)
    classifier = nn.Linear(features.shape[1], 2)
    optimizer = torch.optim.Adam(classifier.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    for _ in range(EPOCHS):
        optimizer.zero_grad(set_to_none=True)
        loss = loss_function(
            classifier(features[train_indices]),
            labels[train_indices],
        )
        loss.backward()
        optimizer.step()

    with torch.inference_mode():
        train_predictions = classifier(features[train_indices]).argmax(dim=-1)
        test_predictions = classifier(features[test_indices]).argmax(dim=-1)
    return {
        "feature_width": features.shape[1],
        "readout_parameter_count": sum(
            parameter.numel() for parameter in classifier.parameters()
        ),
        "train_accuracy": float(
            (train_predictions == labels[train_indices]).float().mean()
        ),
        "test_accuracy": float(
            (test_predictions == labels[test_indices]).float().mean()
        ),
    }


def _learning_feature_maps(
    increments: torch.Tensor,
    reference_maps: dict[str, torch.Tensor],
    signature_levels: tuple[torch.Tensor, ...],
    seed: int,
) -> dict[str, torch.Tensor]:
    """Add the two randomized maps to exact reference features."""
    feature_maps = dict(reference_maps)
    selective_core = SelectiveTensorSketchCore(PATH_DIM, SKETCH_DIM, seed)
    selective_prefix, _ = selective_core(increments)
    feature_maps["selective_tensorsketch"] = selective_prefix[:, -1]
    feature_maps["full_level_countsketch"] = _full_level_count_sketch(
        signature_levels,
        FULL_SKETCH_DIM,
        seed + 30000,
    )
    return feature_maps


def _run_learning_trial(
    increments: torch.Tensor,
    labels: torch.Tensor,
    reference_maps: dict[str, torch.Tensor],
    signature_levels: tuple[torch.Tensor, ...],
    seed: int,
) -> dict[str, object]:
    """Train all linear readouts on the same split and sketch seed."""
    train_indices, test_indices = _stratified_split(labels, seed + 100)
    feature_maps = _learning_feature_maps(
        increments,
        reference_maps,
        signature_levels,
        seed,
    )
    conditions = {
        name: _train_readout(
            features,
            labels,
            train_indices,
            test_indices,
            seed + 50000,
        )
        for name, features in feature_maps.items()
    }
    return {"seed": seed, "conditions": conditions}


def _summarize_learning_runs(
    runs: list[dict[str, object]],
) -> dict[str, dict[str, float]]:
    """Summarize paired linear-probe accuracy across task splits."""
    summary = {}
    first_conditions = cast(dict[str, object], runs[0]["conditions"])
    for condition in first_conditions:
        train_accuracy = [
            _learning_metrics(run, condition)["train_accuracy"] for run in runs
        ]
        test_accuracy = [
            _learning_metrics(run, condition)["test_accuracy"] for run in runs
        ]
        summary[condition] = {
            "mean_train_accuracy": statistics.mean(train_accuracy),
            "mean_test_accuracy": statistics.mean(test_accuracy),
            "test_accuracy_population_std": statistics.pstdev(test_accuracy),
        }
    return summary


def _learning_metrics(
    run: dict[str, object],
    condition: str,
) -> dict[str, float]:
    """Return typed metrics for one recorded learning condition."""
    conditions = cast(dict[str, object], run["conditions"])
    return cast(dict[str, float], conditions[condition])


def _learning_experiment() -> dict[str, object]:
    """Probe quadratic interaction capacity across paired splits."""
    increments, labels = _quadratic_order_dataset()
    exact, log, signature_levels, _, _ = _reference_kernel_features(
        increments,
        PATH_DIM,
    )
    reference_maps = {"signature": exact, "log_signature": log}
    runs = [
        _run_learning_trial(
            increments,
            labels,
            reference_maps,
            signature_levels,
            seed,
        )
        for seed in LEARNING_SEEDS
    ]
    summary = _summarize_learning_runs(runs)

    return {
        "task": (
            "Binary label is positive iff the product of two endpoint "
            "coordinates is positive."
        ),
        "unique_paths": len(labels),
        "train_paths_per_split": 12,
        "test_paths_per_split": 4,
        "epochs": EPOCHS,
        "optimizer": "Adam",
        "learning_rate": LEARNING_RATE,
        "paired_splits": True,
        "runs": runs,
        "summary": summary,
    }


def _gram_rmse(features: torch.Tensor, target_gram: torch.Tensor) -> float:
    """Return the root mean squared error between Gram matrices."""
    gram = features @ features.T
    return float(torch.mean((gram - target_gram).square()).sqrt())


def _git_commit() -> str | None:
    """Return the current repository revision when Git is available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _source_hashes() -> dict[str, str]:
    """Hash the model and experiment sources used in the run."""
    repository_root = Path(__file__).resolve().parents[2]
    paths = (
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/selective_tensorsketch.py"),
    )
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in paths
    }


def run_experiment(path_seed: int = 8127) -> dict[str, object]:
    """Run the paired kernel-error and linear-probe studies."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        kernel_error = _kernel_error_experiment(path_seed)
        learning = _learning_experiment()
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "selective_tensorsketch_depth_two_signature",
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
        "path_dim": PATH_DIM,
        "sketch_dim": SKETCH_DIM,
        "full_level_sketch_dim": FULL_SKETCH_DIM,
        "kernel_error": kernel_error,
        "learning": learning,
        "scope": (
            "Attributed TensorSketch adaptation. The fixed-input kernel "
            "error and small linear-probe task do not establish originality, "
            "broad generalization, or runtime advantage."
        ),
    }


def main() -> None:
    """Run the paired studies and write reproducibility metadata."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/selective_tensorsketch.json"),
    )
    parser.add_argument("--path-seed", type=int, default=8127)
    args = parser.parse_args()

    result = run_experiment(args.path_seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
