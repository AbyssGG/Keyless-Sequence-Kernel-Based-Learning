"""Tests for the trainable E4 associative-recall classifier."""

from __future__ import annotations

import torch

from experiments.synthetic.e4_trainable_associative_recall import (
    E4AssociativeRecallClassifier,
    _make_config,
    _make_dense_model,
    _make_e4_model,
)


def test_e4_classifier_backpropagates_through_embedding_and_readout() -> None:
    """The trainable token lift and classifier should receive finite grads."""
    torch.manual_seed(24)
    model = E4AssociativeRecallClassifier(_make_config(), 16, seed=25)
    token_ids = torch.randint(1, 22, (3, 10))

    logits = model(token_ids)
    loss = logits.square().mean()
    loss.backward()

    assert logits.shape == (3, 4)
    assert torch.isfinite(loss)
    assert model.embedding.weight.grad is not None
    assert model.classifier.weight.grad is not None
    assert torch.isfinite(model.embedding.weight.grad).all()
    assert torch.isfinite(model.classifier.weight.grad).all()


def test_e4_state_dict_restores_the_fixed_sketch_map() -> None:
    """Loading a state dict should restore outputs and sketch buffers."""
    torch.manual_seed(26)
    source = E4AssociativeRecallClassifier(_make_config(), 8, seed=27)
    restored = E4AssociativeRecallClassifier(_make_config(), 8, seed=28)
    restored.load_state_dict(source.state_dict())
    token_ids = torch.randint(1, 22, (2, 10))

    torch.testing.assert_close(source(token_ids), restored(token_ids))
    for source_hash, restored_hash in zip(
        source.core.hash_vectors,
        restored.core.hash_vectors,
    ):
        torch.testing.assert_close(source_hash, restored_hash)
    for source_sign, restored_sign in zip(
        source.core.sign_vectors,
        restored.core.sign_vectors,
    ):
        torch.testing.assert_close(source_sign, restored_sign)


def test_e4_and_dense_models_start_with_identical_embeddings() -> None:
    """The paired task comparison should begin from one embedding matrix."""
    seed = 29
    dense = _make_dense_model(seed)
    compressed = _make_e4_model(
        seed,
        sketch_dim=16,
        reference_embedding=dense.embedding.weight.detach(),
    )

    torch.testing.assert_close(
        dense.embedding.weight,
        compressed.embedding.weight,
    )
