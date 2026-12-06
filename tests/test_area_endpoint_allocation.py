"""Tests for the controlled E2 feature-allocation experiment."""

import torch

from experiments.synthetic.area_endpoint_allocation import (
    SEQUENCE_LENGTH,
    _fit_ridge_classifier,
    _endpoint_only_features,
    _make_dataset,
    _make_teacher,
    _summarize_runs,
)
from experiments.synthetic.selective_tensorsketch import (
    _full_level_count_sketch,
)
from kskbl import SelectiveTensorSketchCore, TruncatedSignatureCore


def test_teacher_is_seeded_and_has_unit_directions() -> None:
    """Paired trials reuse deterministic unit teacher directions."""
    first = _make_teacher(31, 4)
    second = _make_teacher(31, 4)

    torch.testing.assert_close(
        first.endpoint_direction, second.endpoint_direction
    )
    torch.testing.assert_close(first.area_direction, second.area_direction)
    torch.testing.assert_close(
        torch.linalg.vector_norm(first.endpoint_direction),
        torch.tensor(1.0),
    )
    torch.testing.assert_close(
        torch.linalg.vector_norm(first.area_direction),
        torch.tensor(1.0),
    )


def test_dataset_is_seeded_and_has_expected_shapes() -> None:
    """Generated paths are reproducible and labels use the binary target."""
    teacher = _make_teacher(37, 2)
    first = _make_dataset(41, 16, 2, teacher)
    second = _make_dataset(41, 16, 2, teacher)

    torch.testing.assert_close(first[0], second[0])
    torch.testing.assert_close(first[1], second[1])
    assert first[0].shape == (16, SEQUENCE_LENGTH, 2)
    assert set(first[1].tolist()) <= {-1.0, 1.0}


def test_selective_feature_width_matches_declared_budget() -> None:
    """The selective feature map uses exact area plus sketch coordinates."""
    path_dim = 4
    sketch_dim = 8
    core = SelectiveTensorSketchCore(path_dim, sketch_dim, seed=53)
    increments = torch.randn(3, SEQUENCE_LENGTH, path_dim)
    prefix_features, _ = core(increments)
    expected_width = 1 + path_dim + path_dim * (path_dim - 1) // 2 + sketch_dim
    signature_core = TruncatedSignatureCore(path_dim, depth=2)
    _, signature_state = signature_core(increments)
    full_sketch = _full_level_count_sketch(
        signature_state.levels,
        path_dim * (path_dim - 1) // 2 + sketch_dim,
        seed=53,
    )

    assert prefix_features.shape == (3, SEQUENCE_LENGTH, expected_width)
    assert full_sketch.shape == (3, expected_width)


def test_endpoint_only_features_match_the_signature_symmetric_term() -> None:
    """The endpoint ablation uses one half of the endpoint outer product."""
    increments = torch.randn(
        5, SEQUENCE_LENGTH, 3, generator=torch.Generator().manual_seed(57)
    )
    endpoint = increments.sum(dim=1)
    features = _endpoint_only_features(increments)

    torch.testing.assert_close(features[:, 1:4], endpoint)
    torch.testing.assert_close(
        features[:, 4:],
        0.5 * torch.einsum("bi,bj->bij", endpoint, endpoint).flatten(1),
    )


def test_ridge_probe_returns_bounded_accuracy_and_finite_error() -> None:
    """The fixed-feature evaluator returns finite metrics on a small fixture."""
    generator = torch.Generator().manual_seed(59)
    train_features = torch.randn(32, 5, generator=generator)
    test_features = torch.randn(16, 5, generator=generator)
    train_features[:, 0] = 1.0
    test_features[:, 0] = 1.0
    train_labels = torch.sign(train_features[:, 1])
    test_labels = torch.sign(test_features[:, 1])
    train_labels[train_labels == 0] = 1
    test_labels[test_labels == 0] = 1

    metrics = _fit_ridge_classifier(
        train_features,
        train_labels,
        test_features,
        test_labels,
    )

    assert 0.0 <= metrics["train_accuracy"] <= 1.0
    assert 0.0 <= metrics["test_accuracy"] <= 1.0
    assert torch.isfinite(torch.tensor(metrics["test_mean_squared_error"]))


def test_summary_keeps_dimension_specific_budget_conditions_separate() -> None:
    """Different area widths use distinct matched whole-sketch budgets."""
    runs = []
    for path_dim in (2, 4, 8):
        area_width = path_dim * (path_dim - 1) // 2
        conditions = {
            "exact_signature": {
                "test_accuracy": 0.8,
                "test_mean_squared_error": 0.2,
            }
        }
        for sketch_dim in (4, 8, 16, 32):
            conditions[f"selective_tensorsketch_r{sketch_dim}"] = {
                "test_accuracy": 0.7,
                "test_mean_squared_error": 0.3,
            }
            full_width = area_width + sketch_dim
            conditions[f"whole_level_countsketch_r{full_width}"] = {
                "test_accuracy": 0.6,
                "test_mean_squared_error": 0.4,
            }
        runs.append(
            {
                "path_dim": path_dim,
                "conditions": conditions,
            }
        )

    summary = _summarize_runs(runs)

    assert set(summary) == {"2", "4", "8"}
    mean_delta = summary["2"]["paired_selective_minus_whole_level_accuracy"][
        "4"
    ]["mean_accuracy_delta"]
    assert abs(mean_delta - 0.1) < 1e-8
