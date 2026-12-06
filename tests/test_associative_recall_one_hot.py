"""Tests for fixed one-hot associative-recall features."""

import torch

from experiments.synthetic.associative_recall_one_hot import (
    KEY_IDS,
    PATH_DIM,
    VALUE_IDS,
    _count_only_baselines,
    _extract_features,
    _make_models,
    make_dataset,
    _make_mapping_split,
)


def test_mapping_splits_are_disjoint_and_label_balanced() -> None:
    """All key-value assignments are held out by mapping, not row."""
    train_split, test_split = make_dataset(20261217)

    assert set(train_split.mappings).isdisjoint(test_split.mappings)
    assert len(train_split.mappings) == 18
    assert len(test_split.mappings) == 6
    assert train_split.labels.bincount().tolist() == [
        train_split.labels.shape[0] // len(VALUE_IDS)
    ] * len(VALUE_IDS)
    assert test_split.labels.bincount().tolist() == [
        test_split.labels.shape[0] // len(VALUE_IDS)
    ] * len(VALUE_IDS)


def test_count_only_baselines_use_query_key_counts() -> None:
    """Finite held-out splits need explicit count-only comparison values."""
    train_split, test_split = make_dataset(20261217)

    train_majority_accuracy, oracle_accuracy = _count_only_baselines(
        train_split,
        test_split,
    )

    assert abs(train_majority_accuracy - 1 / 12) < 1e-6
    assert abs(oracle_accuracy - 5 / 12) < 1e-6
    assert oracle_accuracy >= train_majority_accuracy


def test_depth_three_order_probe_does_not_encode_pair_adjacency() -> None:
    """The proposed order-coordinate probe cannot distinguish a binding."""
    first = _make_mapping_split([(5, 6, 7, 8)])
    second = _make_mapping_split([(6, 5, 7, 8)])
    first_index = int(torch.nonzero(first.tokens[:, -1] == KEY_IDS[0])[0])
    second_index = int(torch.nonzero(second.tokens[:, -1] == KEY_IDS[0])[0])

    model = _make_models(20261218)["signature_d3"]
    features = _extract_features(
        model,
        torch.stack(
            (
                first.tokens[first_index],
                second.tokens[second_index],
            )
        ),
    )
    triple_order_probe = _triple_order_probe(features)

    assert first.labels[first_index] != second.labels[second_index]
    assert torch.equal(triple_order_probe[0], triple_order_probe[1])
    assert torch.equal(triple_order_probe[0], torch.ones(len(VALUE_IDS)))


def test_fixed_features_support_readout_backpropagation() -> None:
    """Features computed without gradients remain valid autograd inputs."""
    split, _ = make_dataset(20261219)
    model = _make_models(20261219)["signature_d2"]
    with torch.no_grad():
        features = _extract_features(model, split.tokens[:8])

    classifier = torch.nn.Linear(features.shape[-1], len(VALUE_IDS))
    loss = torch.nn.functional.cross_entropy(
        classifier(features),
        split.labels[:8],
    )
    loss.backward()

    assert not torch.is_inference(features)
    assert classifier.weight.grad is not None


def _triple_order_probe(features: torch.Tensor) -> torch.Tensor:
    """Compute the rejected sum of S^(3)_(k,c,k) coordinates."""
    level_three_offset = 1 + PATH_DIM + PATH_DIM**2
    probe = features.new_zeros((features.shape[0], len(VALUE_IDS)))
    for class_index, value_id in enumerate(VALUE_IDS):
        for key_id in KEY_IDS:
            coordinate = (
                level_three_offset
                + (key_id * PATH_DIM + value_id) * PATH_DIM
                + key_id
            )
            probe[:, class_index] += features[:, coordinate]
    return probe
