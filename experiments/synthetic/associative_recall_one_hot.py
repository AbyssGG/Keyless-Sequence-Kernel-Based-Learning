"""Train linear readouts on fixed one-hot signature features."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import itertools
import json
import platform
import random
import statistics
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from collections.abc import Iterator
from typing import TypedDict, cast

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from kskbl import (
    KSKBLConfig,
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)

RUN_SEEDS = (20261217, 20261218, 20261219)
KEY_IDS = (1, 2, 3, 4)
VALUE_IDS = (5, 6, 7, 8)
QUERY_MARKER_ID = 9
VOCAB_SIZE = 10
PATH_DIM = 10
TRAIN_MAPPING_COUNT = 18
TEST_MAPPING_COUNT = 6
EPOCHS = 301
LEARNING_RATE = 0.01
SKETCH_DIMS = (64, 128)
SKETCH_SEED_OFFSET = 50000


class ConditionMetrics(TypedDict):
    """Metrics recorded for one fixed-feature readout."""

    initial_train_loss: float
    final_train_loss: float
    test_loss: float
    train_accuracy: float
    test_accuracy: float
    parameter_count: int
    trainable_parameter_count: int
    feature_size: int


class RunRecord(TypedDict):
    """Metrics and data sizes for one paired mapping split."""

    seed: int
    train_examples: int
    test_examples: int
    train_mappings: int
    test_mappings: int
    count_only_train_majority_test_accuracy: float
    count_only_test_oracle_accuracy: float
    conditions: dict[str, ConditionMetrics]


@dataclass(frozen=True)
class SequenceSplit:
    """Hold fixed-length sequences, labels, and assignment mappings."""

    tokens: torch.Tensor
    labels: torch.Tensor
    mappings: tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class ReadoutData:
    """Precomputed train and test features for one fixed-feature condition."""

    train_features: torch.Tensor
    train_labels: torch.Tensor
    test_features: torch.Tensor
    test_labels: torch.Tensor


def _make_mapping_split(
    mappings: list[tuple[int, ...]],
) -> SequenceSplit:
    """Expand mappings over all queries and all binding orders."""
    sequences = []
    labels = []
    for mapping in mappings:
        values_by_key = dict(zip(KEY_IDS, mapping))
        for query_key in KEY_IDS:
            for key_order in itertools.permutations(KEY_IDS):
                sequence = tuple(
                    token_id
                    for key in key_order
                    for token_id in (key, values_by_key[key])
                ) + (QUERY_MARKER_ID, query_key)
                sequences.append(sequence)
                labels.append(values_by_key[query_key] - VALUE_IDS[0])

    return SequenceSplit(
        tokens=torch.tensor(sequences, dtype=torch.long),
        labels=torch.tensor(labels, dtype=torch.long),
        mappings=tuple(mappings),
    )


def make_dataset(seed: int) -> tuple[SequenceSplit, SequenceSplit]:
    """Create disjoint train and test sets of value assignments."""
    rng = random.Random(seed)
    mappings = list(itertools.permutations(VALUE_IDS))
    rng.shuffle(mappings)
    train_mappings = mappings[:TRAIN_MAPPING_COUNT]
    test_mappings = mappings[TRAIN_MAPPING_COUNT:]
    return (
        _make_mapping_split(train_mappings),
        _make_mapping_split(test_mappings),
    )


def _count_only_baselines(
    train_split: SequenceSplit,
    test_split: SequenceSplit,
) -> tuple[float, float]:
    """Measure trained and oracle baselines using only token counts.

    All token counts are fixed except the final query key, which appears a
    second time. Therefore, a count-only classifier can condition on that
    key. The trained baseline predicts the train-split majority value for
    each query key. The oracle baseline chooses the test-split majority and
    is an upper bound for any count-only prediction on that split.
    """
    train_majority_by_key = {}
    for query_key in KEY_IDS:
        query_mask = train_split.tokens[:, -1] == query_key
        label_counts = torch.bincount(
            train_split.labels[query_mask],
            minlength=len(VALUE_IDS),
        )
        train_majority_by_key[query_key] = int(label_counts.argmax())

    test_predictions = torch.tensor(
        [
            train_majority_by_key[int(query_key)]
            for query_key in test_split.tokens[:, -1]
        ],
        dtype=torch.long,
        device=test_split.labels.device,
    )
    train_majority_accuracy = float(
        (test_predictions == test_split.labels).float().mean()
    )

    oracle_correct = 0
    for query_key in KEY_IDS:
        query_mask = test_split.tokens[:, -1] == query_key
        label_counts = torch.bincount(
            test_split.labels[query_mask],
            minlength=len(VALUE_IDS),
        )
        oracle_correct += int(label_counts.max())
    oracle_accuracy = oracle_correct / test_split.labels.numel()
    return train_majority_accuracy, oracle_accuracy


def _one_hot_embedding() -> torch.Tensor:
    """Return an embedding that maps each token to its coordinate basis."""
    weights = torch.zeros(VOCAB_SIZE, PATH_DIM)
    weights[1:, 1:] = torch.eye(VOCAB_SIZE - 1)
    return weights


def _make_models(seed: int) -> dict[str, nn.Module]:
    """Build feature models with fixed one-hot embeddings."""
    models: dict[str, nn.Module] = {}
    for depth in (2, 3):
        config = KSKBLConfig(
            vocab_size=VOCAB_SIZE,
            embedding_dim=PATH_DIM,
            signature_depth=depth,
            num_classes=len(VALUE_IDS),
            padding_idx=0,
            append_clock=False,
        )
        torch.manual_seed(seed)
        models[f"signature_d{depth}"] = KSKBLSequenceClassifier(config)

    depth_two_config = KSKBLConfig(
        vocab_size=VOCAB_SIZE,
        embedding_dim=PATH_DIM,
        signature_depth=2,
        num_classes=len(VALUE_IDS),
        padding_idx=0,
        append_clock=False,
    )
    torch.manual_seed(seed)
    models["log_signature_d2"] = LogSignatureSequenceClassifier(
        depth_two_config
    )
    for sketch_dim in SKETCH_DIMS:
        torch.manual_seed(seed)
        models[f"e2_r{sketch_dim}"] = SelectiveTensorSketchSequenceClassifier(
            config=depth_two_config,
            sketch_dim=sketch_dim,
            seed=seed + SKETCH_SEED_OFFSET,
        )

    one_hot_weights = _one_hot_embedding()
    for model in models.values():
        embedding = cast(nn.Embedding, model.get_submodule("embedding"))
        with torch.no_grad():
            embedding.weight.copy_(one_hot_weights)
        embedding.weight.requires_grad_(False)
    return models


def _extract_features(
    model: nn.Module,
    tokens: torch.Tensor,
) -> torch.Tensor:
    """Compute fixed final-prefix features for a token split."""
    embedding = cast(nn.Embedding, model.get_submodule("embedding"))
    core = model.get_submodule("core")
    increments = embedding(tokens)
    prefix_features, _ = cast(
        tuple[torch.Tensor, object],
        core(increments),
    )
    return prefix_features[:, -1].detach()


def _fit_readout(
    classifier: nn.Linear,
    train_features: torch.Tensor,
    train_labels: torch.Tensor,
    optimizer: torch.optim.Optimizer,
    loss_function: nn.CrossEntropyLoss,
) -> float:
    """Optimize a classifier and return its first-epoch loss."""
    initial_loss = 0.0
    for epoch in range(EPOCHS):
        classifier.train()
        optimizer.zero_grad(set_to_none=True)
        logits = classifier(train_features)
        loss = loss_function(logits, train_labels)
        if epoch == 0:
            initial_loss = float(loss.detach())
        loss.backward()
        optimizer.step()
    return initial_loss


def _evaluate_readout(
    classifier: nn.Linear,
    features: torch.Tensor,
    labels: torch.Tensor,
    loss_function: nn.CrossEntropyLoss,
) -> tuple[float, float]:
    """Return cross-entropy loss and accuracy for one split."""
    classifier.eval()
    with torch.inference_mode():
        logits = classifier(features)
        loss = float(loss_function(logits, labels))
        accuracy = float((logits.argmax(dim=-1) == labels).float().mean())
    return loss, accuracy


def _train_readout(
    model: nn.Module,
    data: ReadoutData,
) -> ConditionMetrics:
    """Fit the model's linear classifier on precomputed fixed features."""
    classifier = cast(nn.Linear, model.get_submodule("classifier"))
    optimizer = torch.optim.Adam(classifier.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_loss = _fit_readout(
        classifier,
        data.train_features,
        data.train_labels,
        optimizer,
        loss_function,
    )
    final_train_loss, train_accuracy = _evaluate_readout(
        classifier,
        data.train_features,
        data.train_labels,
        loss_function,
    )
    test_loss, test_accuracy = _evaluate_readout(
        classifier,
        data.test_features,
        data.test_labels,
        loss_function,
    )

    return {
        "initial_train_loss": initial_loss,
        "final_train_loss": final_train_loss,
        "test_loss": test_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "parameter_count": sum(
            parameter.numel() for parameter in model.parameters()
        ),
        "trainable_parameter_count": sum(
            parameter.numel()
            for parameter in model.parameters()
            if parameter.requires_grad
        ),
        "feature_size": data.train_features.shape[-1],
    }


def _source_hashes(
    additional_sources: tuple[Path, ...] = (),
) -> dict[str, str]:
    """Hash the model and experiment sources used by this run."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/associative_recall_one_hot.py"),
    ) + additional_sources
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in source_paths
    }


def _git_commit() -> str | None:
    """Return the current Git revision when available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _runtime_metadata(
    additional_sources: tuple[Path, ...] = (),
) -> dict[str, object]:
    """Collect the environment and source provenance for an experiment."""
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "working_tree_dirty": _working_tree_dirty(),
        "source_sha256": _source_hashes(additional_sources),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "torch_num_threads": 1,
    }


def _training_metadata(
    additional_fields: dict[str, object],
) -> dict[str, object]:
    """Return shared optimization metadata with experiment-specific fields."""
    metadata: dict[str, object] = {
        "epochs": EPOCHS,
        "optimizer": "Adam",
        "learning_rate": LEARNING_RATE,
        "seeds": list(RUN_SEEDS),
        "full_batch": True,
    }
    metadata.update(additional_fields)
    return metadata


def _extract_split_features(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Compute detached train and test features for one model."""
    with torch.no_grad():
        train_features = _extract_features(model, train_split.tokens)
        test_features = _extract_features(model, test_split.tokens)
    return train_features, test_features


def _initialize_readout(model: nn.Module, seed: int) -> None:
    """Apply the paired deterministic classifier initialization."""
    classifier = cast(nn.Linear, model.get_submodule("classifier"))
    torch.manual_seed(seed)
    nn.init.xavier_uniform_(classifier.weight)
    nn.init.zeros_(classifier.bias)


def _fit_readout_condition(
    model: nn.Module,
    data: ReadoutData,
    seed: int,
) -> ConditionMetrics:
    """Initialize and train one linear readout condition."""
    _initialize_readout(model, seed)
    return _train_readout(model, data)


def _make_run_record(
    seed: int,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    conditions: dict[str, ConditionMetrics],
) -> RunRecord:
    """Create a reproducible run record including count-only controls."""
    train_count_accuracy, oracle_count_accuracy = _count_only_baselines(
        train_split,
        test_split,
    )
    return {
        "seed": seed,
        "train_examples": int(train_split.tokens.shape[0]),
        "test_examples": int(test_split.tokens.shape[0]),
        "train_mappings": len(train_split.mappings),
        "test_mappings": len(test_split.mappings),
        "count_only_train_majority_test_accuracy": train_count_accuracy,
        "count_only_test_oracle_accuracy": oracle_count_accuracy,
        "conditions": conditions,
    }


def _summarize_count_only_baselines(
    runs: list[RunRecord],
) -> dict[str, float]:
    """Summarize the train-fitted and oracle count-only controls."""
    train_accuracy = [
        run["count_only_train_majority_test_accuracy"] for run in runs
    ]
    oracle_accuracy = [run["count_only_test_oracle_accuracy"] for run in runs]
    return {
        "train_majority_mean_test_accuracy": statistics.mean(train_accuracy),
        "train_majority_population_std_test_accuracy": statistics.pstdev(
            train_accuracy
        ),
        "test_oracle_mean_accuracy": statistics.mean(oracle_accuracy),
        "test_oracle_population_std_accuracy": statistics.pstdev(
            oracle_accuracy
        ),
    }


def _write_result(output_path: Path, result: dict[str, object]) -> None:
    """Serialize an experiment result to JSON and print the same record."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result_json = json.dumps(result, indent=2) + "\n"
    output_path.write_text(result_json, encoding="utf-8")
    print(result_json)


@contextmanager
def _single_cpu_thread() -> Iterator[None]:
    """Temporarily use one PyTorch CPU thread for repeatable small runs."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        yield
    finally:
        torch.set_num_threads(previous_threads)


def _summarize_runs(
    runs: list[RunRecord],
) -> dict[str, dict[str, float]]:
    """Summarize learned test accuracy and loss over paired runs."""
    summary: dict[str, dict[str, float]] = {}
    condition_names = runs[0]["conditions"].keys()
    for condition_name in condition_names:
        condition_runs = [run["conditions"][condition_name] for run in runs]
        test_accuracies = [item["test_accuracy"] for item in condition_runs]
        test_losses = [item["test_loss"] for item in condition_runs]
        summary[condition_name] = {
            "mean_test_accuracy": statistics.mean(test_accuracies),
            "population_std_test_accuracy": statistics.pstdev(test_accuracies),
            "mean_test_loss": statistics.mean(test_losses),
        }
    return summary


def run_experiment() -> dict[str, object]:
    """Run the fixed-feature capacity diagnostic on CPU."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs: list[RunRecord] = []
        for seed in RUN_SEEDS:
            train_split, test_split = make_dataset(seed)
            models = _make_models(seed)
            conditions: dict[str, ConditionMetrics] = {}

            for name, model in models.items():
                train_features, test_features = _extract_split_features(
                    model,
                    train_split,
                    test_split,
                )
                conditions[name] = _fit_readout_condition(
                    model,
                    ReadoutData(
                        train_features=train_features,
                        train_labels=train_split.labels,
                        test_features=test_features,
                        test_labels=test_split.labels,
                    ),
                    seed,
                )

            runs.append(
                _make_run_record(seed, train_split, test_split, conditions)
            )
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "one_hot_associative_recall_capacity",
        "protocol_revision": 2,
        "protocol_revision_reason": (
            "The proposed depth-three coordinate witness was falsified: "
            "signature coordinates aggregate time-ordered interactions and "
            "do not encode adjacency in the key-value list. The fixed-feature "
            "readout conditions and data split were retained."
        ),
        **_runtime_metadata(),
        "dataset": {
            "rule": "return the value bound to the final query key",
            "key_ids": list(KEY_IDS),
            "value_ids": list(VALUE_IDS),
            "query_marker_id": QUERY_MARKER_ID,
            "sequence_length": 10,
            "all_mapping_count": 24,
            "train_mappings": TRAIN_MAPPING_COUNT,
            "test_mappings": TEST_MAPPING_COUNT,
            "train_examples_per_seed": TRAIN_MAPPING_COUNT
            * len(KEY_IDS)
            * len(tuple(itertools.permutations(KEY_IDS))),
            "test_examples_per_seed": TEST_MAPPING_COUNT
            * len(KEY_IDS)
            * len(tuple(itertools.permutations(KEY_IDS))),
            "uniform_mapping_reference_accuracy": 1 / len(VALUE_IDS),
            "count_only_rule": (
                "The token bag reveals the repeated query key. The trained "
                "baseline predicts its train-split majority label; the "
                "oracle baseline uses the test-split majority label."
            ),
            "mapping_splits_disjoint": True,
        },
        "embedding": {
            "type": "fixed one-hot",
            "dimension": PATH_DIM,
            "trainable": False,
        },
        "training": _training_metadata(
            {
                "sketch_seed_offset": SKETCH_SEED_OFFSET,
                "sketch_dims": list(SKETCH_DIMS),
                "paired_conditions": True,
                "only_linear_readout_trainable": True,
            }
        ),
        "runs": runs,
        "count_only_baseline_summary": (_summarize_count_only_baselines(runs)),
        "summary": _summarize_runs(runs),
        "scope": (
            "Fixed one-hot feature-capacity diagnostic. It isolates linear "
            "readout learnability from token-embedding learning and does not "
            "establish broad sequence generalization, runtime, or originality."
        ),
    }


def main() -> None:
    """Run the diagnostic and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/associative_recall_one_hot.json"),
    )
    args = parser.parse_args()

    _write_result(args.output, run_experiment())


if __name__ == "__main__":
    main()
