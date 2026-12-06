"""Evaluate CountSketch compression of depth-three signature readouts."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.associative_recall_one_hot import (
    PATH_DIM,
    RUN_SEEDS,
    VALUE_IDS,
    ConditionMetrics,
    ReadoutData,
    RunRecord,
    _extract_split_features,
    _fit_readout_condition,
    _make_models,
    _make_run_record,
    _runtime_metadata,
    _single_cpu_thread,
    _summarize_count_only_baselines,
    _summarize_runs,
    _training_metadata,
    _write_result,
    make_dataset,
)

SKETCH_DIMS = (64, 128, 256, 512)
SKETCH_SEED_OFFSET = 100000
CLASS_COUNT = len(VALUE_IDS)
LOWER_LEVEL_WIDTH = 1 + PATH_DIM + PATH_DIM**2
LEVEL_THREE_WIDTH = PATH_DIM**3


@dataclass(frozen=True)
class CountSketchMap:
    """Fixed hash and sign vectors for a CountSketch projection."""

    hash_indices: torch.Tensor
    signs: torch.Tensor
    output_dim: int


class ReadoutOnly(nn.Module):
    """Trainable linear readout for precomputed fixed features."""

    def __init__(self, input_dim: int) -> None:
        super().__init__()
        self.classifier = nn.Linear(input_dim, CLASS_COUNT)

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        """Map one fixed feature vector to output-class logits."""
        return cast(torch.Tensor, self.classifier(features))


def make_count_sketch(
    input_dim: int,
    output_dim: int,
    seed: int,
) -> CountSketchMap:
    """Create a reproducible one-sparse-per-column random projection.

    Args:
        input_dim: Number of coordinates in the dense signature level.
        output_dim: Number of output sketch coordinates.
        seed: Random seed for independent hash and sign draws.

    Returns:
        A fixed map with one signed nonzero per input coordinate.

    Raises:
        ValueError: If either dimension is not positive.
    """
    if input_dim <= 0 or output_dim <= 0:
        raise ValueError("input_dim and output_dim must be positive.")

    generator = torch.Generator(device="cpu")
    generator.manual_seed(seed)
    hash_indices = torch.randint(
        output_dim,
        (input_dim,),
        generator=generator,
    )
    signs = torch.randint(
        0,
        2,
        (input_dim,),
        generator=generator,
        dtype=torch.int64,
    ).to(torch.get_default_dtype())
    signs.mul_(2).sub_(1)
    return CountSketchMap(hash_indices, signs, output_dim)


def apply_count_sketch(
    features: torch.Tensor,
    sketch: CountSketchMap,
) -> torch.Tensor:
    """Project feature rows with a fixed CountSketch map.

    Args:
        features: Tensor with shape [batch, input_dim].
        sketch: Hash and sign vectors matching input_dim.

    Returns:
        Tensor with shape [batch, sketch.output_dim].

    Raises:
        ValueError: If the feature width and sketch input width differ.
    """
    if features.ndim != 2:
        raise ValueError("features must have rank two.")
    if features.shape[1] != sketch.hash_indices.numel():
        raise ValueError("sketch input width must match features.")
    if sketch.signs.shape != sketch.hash_indices.shape:
        raise ValueError("hash and sign vectors must have matching shapes.")

    hash_indices = sketch.hash_indices.to(device=features.device)
    signs = sketch.signs.to(device=features.device, dtype=features.dtype)
    output = features.new_zeros((features.shape[0], sketch.output_dim))
    return output.scatter_add(
        1,
        hash_indices.unsqueeze(0).expand(features.shape[0], -1),
        features * signs,
    )


def project_signature_features(
    features: torch.Tensor,
    sketch: CountSketchMap,
) -> torch.Tensor:
    """Keep signature levels zero to two exact and sketch level three."""
    expected_width = LOWER_LEVEL_WIDTH + LEVEL_THREE_WIDTH
    if features.ndim != 2 or features.shape[1] != expected_width:
        raise ValueError("features must contain a depth-three signature.")
    if sketch.hash_indices.numel() != LEVEL_THREE_WIDTH:
        raise ValueError("sketch width must match the level-three tensor.")

    exact_levels = features[:, :LOWER_LEVEL_WIDTH]
    third_level = features[:, LOWER_LEVEL_WIDTH:]
    projected_level = apply_count_sketch(third_level, sketch)
    return torch.cat((exact_levels, projected_level), dim=-1)


def _project_split(
    features: torch.Tensor,
    sketch: CountSketchMap,
) -> torch.Tensor:
    """Project a fixed split without recording an autograd graph."""
    with torch.no_grad():
        return project_signature_features(features, sketch)


def _fit_condition(
    features: torch.Tensor,
    train_labels: torch.Tensor,
    test_features: torch.Tensor,
    test_labels: torch.Tensor,
    seed: int,
) -> ConditionMetrics:
    """Train a linear readout on one projected feature split."""
    model = ReadoutOnly(features.shape[-1])
    return _fit_readout_condition(
        model,
        ReadoutData(
            train_features=features,
            train_labels=train_labels,
            test_features=test_features,
            test_labels=test_labels,
        ),
        seed,
    )


def run_experiment() -> dict[str, object]:
    """Run the paired dense-versus-sketched readout experiment on CPU."""
    with _single_cpu_thread():
        runs: list[RunRecord] = []
        for seed in RUN_SEEDS:
            train_split, test_split = make_dataset(seed)
            model = _make_models(seed)["signature_d3"]
            train_features, test_features = _extract_split_features(
                model,
                train_split,
                test_split,
            )
            dense_data = ReadoutData(
                train_features=train_features,
                train_labels=train_split.labels,
                test_features=test_features,
                test_labels=test_split.labels,
            )
            condition_metrics: dict[str, ConditionMetrics] = {
                "signature_d3_exact": _fit_readout_condition(
                    model,
                    dense_data,
                    seed,
                )
            }
            for sketch_dim in SKETCH_DIMS:
                sketch = make_count_sketch(
                    LEVEL_THREE_WIDTH,
                    sketch_dim,
                    seed + SKETCH_SEED_OFFSET + sketch_dim,
                )
                projected_train = _project_split(train_features, sketch)
                projected_test = _project_split(test_features, sketch)
                condition_metrics[f"signature_d3_countsketch_{sketch_dim}"] = (
                    _fit_condition(
                        projected_train,
                        train_split.labels,
                        projected_test,
                        test_split.labels,
                        seed,
                    )
                )

            runs.append(
                _make_run_record(
                    seed,
                    train_split,
                    test_split,
                    condition_metrics,
                )
            )

    return {
        "experiment": "signature_level3_countsketch_recall",
        **_runtime_metadata(
            (Path("experiments/synthetic/signature_level3_countsketch.py"),)
        ),
        "data_source": (
            "Same deterministic mapping splits as the fixed one-hot "
            "associative-recall diagnostic."
        ),
        "sketch": {
            "family": "CountSketch",
            "input_width": LEVEL_THREE_WIDTH,
            "output_widths": list(SKETCH_DIMS),
            "seed_offset": SKETCH_SEED_OFFSET,
            "independent_map_per_width_and_run": True,
        },
        "projection": {
            "exact_levels": [0, 1, 2],
            "projected_level": 3,
            "embedding": "fixed one-hot",
            "trainable_parameters": "linear readout only",
        },
        "training": _training_metadata(
            {"paired_split_and_initialization": True}
        ),
        "count_only_baseline_summary": (_summarize_count_only_baselines(runs)),
        "runs": runs,
        "summary": _summarize_runs(runs),
        "scope": (
            "A fixed linear sketch compresses only the classifier input. "
            "The dense signature core is still computed; no runtime, core "
            "state, or total activation-memory savings are established."
        ),
    }


def main() -> None:
    """Run the diagnostic and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/signature_level3_countsketch.json"),
    )
    args = parser.parse_args()

    _write_result(args.output, run_experiment())


if __name__ == "__main__":
    main()
