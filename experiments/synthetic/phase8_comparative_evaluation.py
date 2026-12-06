"""Compare attributed KSKBL variants with compact neural baselines."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import statistics
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict, cast

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from experiments.synthetic.variable_length_order import (
    EPOCHS,
    FEATURE_SIZES,
    LEARNING_RATE,
    MAX_SEQUENCE_LENGTH,
    SequenceSplit,
    _make_models as _make_signature_models,
    make_dataset,
)

RUN_SEEDS = (20261232, 20261233, 20261234)
GRU_EMBEDDING_DIM = 2
GRU_HIDDEN_DIM = 2
TRANSFORMER_DIM = 2
TRANSFORMER_FEED_FORWARD_DIM = 2
LATENCY_BATCH_SIZES = (1, 128)
LATENCY_WARMUP_RUNS = 5
LATENCY_REPEATS = 31
BASELINE_SEED_OFFSET = 100000
FEATURE_WIDTHS = {
    "signature": FEATURE_SIZES["signature"],
    "log_signature": FEATURE_SIZES["log_signature"],
    "e2_r4": FEATURE_SIZES["e2_r4"],
    "e2_r8": FEATURE_SIZES["e2_r8"],
    "gru": GRU_HIDDEN_DIM,
    "causal_transformer": TRANSFORMER_DIM,
}


class ConditionMetrics(TypedDict):
    """Training measurements for one model and one data seed."""

    initial_train_loss: float
    final_train_loss: float
    test_loss: float
    train_accuracy: float
    test_accuracy: float
    parameter_count: int
    parameter_bytes_fp32: int
    buffer_bytes: int
    parameter_and_buffer_bytes: int
    feature_width: int
    training_seconds: float
    train_sequences_per_second: float
    train_valid_tokens_per_second: float


class RunRecord(TypedDict):
    """Per-seed results on one paired train/test split."""

    seed: int
    train_sequences: int
    test_sequences: int
    train_valid_tokens: int
    test_valid_tokens: int
    conditions: dict[str, ConditionMetrics]


def _sinusoidal_positions(
    max_length: int,
    model_dim: int,
) -> torch.Tensor:
    """Create a fixed sinusoidal position table."""
    positions = torch.arange(max_length, dtype=torch.float32).unsqueeze(1)
    scales = torch.exp(
        torch.arange(0, model_dim, 2, dtype=torch.float32)
        * (-math.log(10000.0) / model_dim)
    )
    encoding = torch.zeros(max_length, model_dim)
    encoding[:, 0::2] = torch.sin(positions * scales)
    encoding[:, 1::2] = torch.cos(
        positions * scales[: encoding[:, 1::2].shape[1]]
    )
    return encoding.unsqueeze(0)


class GRUSequenceClassifier(nn.Module):
    """Classify a sequence from the GRU output at its final valid token."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(5, GRU_EMBEDDING_DIM, padding_idx=0)
        self.gru = nn.GRU(
            input_size=GRU_EMBEDDING_DIM,
            hidden_size=GRU_HIDDEN_DIM,
            batch_first=True,
        )
        self.classifier = nn.Linear(GRU_HIDDEN_DIM, 2)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Return binary logits for padded token sequences.

        Args:
            token_ids: Integer tensor with shape [batch, padded_length].
            lengths: Integer tensor with shape [batch] and values in
                [1, padded_length].

        Returns:
            Logits with shape [batch, 2].
        """
        embedded = self.embedding(token_ids)
        recurrent_outputs, _ = self.gru(embedded)
        batch_indices = torch.arange(
            token_ids.shape[0], device=token_ids.device
        )
        final_indices = lengths.to(token_ids.device) - 1
        final_outputs = recurrent_outputs[batch_indices, final_indices]
        return cast(torch.Tensor, self.classifier(final_outputs))


class CausalTransformerClassifier(nn.Module):
    """Classify from a compact causal Transformer encoder layer."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(5, TRANSFORMER_DIM, padding_idx=0)
        self.register_buffer(
            "position_encoding",
            _sinusoidal_positions(MAX_SEQUENCE_LENGTH, TRANSFORMER_DIM),
        )
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=TRANSFORMER_DIM,
            nhead=1,
            dim_feedforward=TRANSFORMER_FEED_FORWARD_DIM,
            dropout=0.0,
            activation="relu",
            batch_first=True,
            norm_first=False,
            bias=False,
        )
        self.encoder = nn.TransformerEncoder(
            encoder_layer,
            num_layers=1,
            enable_nested_tensor=False,
        )
        self.classifier = nn.Linear(TRANSFORMER_DIM, 2)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Return binary logits using causal attention and a padding mask.

        Args:
            token_ids: Integer tensor with shape [batch, padded_length].
            lengths: Integer tensor with shape [batch] and values in
                [1, padded_length].

        Returns:
            Logits with shape [batch, 2].
        """
        padded_length = token_ids.shape[1]
        position_table = cast(torch.Tensor, self.position_encoding)
        position_encoding = position_table[:, :padded_length]
        embedded = self.embedding(token_ids) + position_encoding
        causal_mask = torch.triu(
            torch.ones(
                padded_length,
                padded_length,
                dtype=torch.bool,
                device=token_ids.device,
            ),
            diagonal=1,
        )
        padding_mask = token_ids.eq(0)
        encoded = self.encoder(
            embedded,
            mask=causal_mask,
            src_key_padding_mask=padding_mask,
        )
        batch_indices = torch.arange(
            token_ids.shape[0], device=token_ids.device
        )
        final_indices = lengths.to(token_ids.device) - 1
        final_outputs = encoded[batch_indices, final_indices]
        return cast(torch.Tensor, self.classifier(final_outputs))


def _make_models(seed: int) -> dict[str, nn.Module]:
    """Build paired KSKBL feature models and small PyTorch baselines."""
    models = _make_signature_models(seed)
    torch.manual_seed(seed + BASELINE_SEED_OFFSET)
    models["gru"] = GRUSequenceClassifier()
    torch.manual_seed(seed + 2 * BASELINE_SEED_OFFSET)
    models["causal_transformer"] = CausalTransformerClassifier()
    return models


def _evaluate(
    model: nn.Module,
    split: SequenceSplit,
) -> tuple[float, float]:
    """Return cross-entropy and accuracy for one complete split."""
    logits = cast(torch.Tensor, model(split.tokens, split.lengths))
    loss = float(nn.functional.cross_entropy(logits, split.labels))
    accuracy = float((logits.argmax(dim=-1) == split.labels).float().mean())
    return loss, accuracy


def _fit_full_batch(
    model: nn.Module,
    train_split: SequenceSplit,
) -> tuple[float, float]:
    """Run the shared full-batch training protocol."""
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_train_loss = 0.0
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
            initial_train_loss = float(loss.detach())
        loss.backward()
        optimizer.step()

    return initial_train_loss, time.perf_counter() - start_time


def _train_one(
    model: nn.Module,
    train_split: SequenceSplit,
    test_split: SequenceSplit,
    feature_width: int,
) -> ConditionMetrics:
    """Train one classifier with the shared full-batch protocol."""
    initial_train_loss, training_seconds = _fit_full_batch(model, train_split)
    model.eval()
    with torch.inference_mode():
        final_train_loss, train_accuracy = _evaluate(model, train_split)
        test_loss, test_accuracy = _evaluate(model, test_split)

    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    buffer_bytes = sum(
        buffer.numel() * buffer.element_size() for buffer in model.buffers()
    )
    train_valid_tokens = int(train_split.lengths.sum())
    return {
        "initial_train_loss": initial_train_loss,
        "final_train_loss": final_train_loss,
        "test_loss": test_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "parameter_count": parameter_count,
        "parameter_bytes_fp32": parameter_count * 4,
        "buffer_bytes": buffer_bytes,
        "parameter_and_buffer_bytes": parameter_count * 4 + buffer_bytes,
        "feature_width": feature_width,
        "training_seconds": training_seconds,
        "train_sequences_per_second": (
            train_split.tokens.shape[0] * EPOCHS / training_seconds
        ),
        "train_valid_tokens_per_second": (
            train_valid_tokens * EPOCHS / training_seconds
        ),
    }


def _measure_batch_latency(
    model: nn.Module,
    batch_tokens: torch.Tensor,
    batch_lengths: torch.Tensor,
    condition: str,
    seed: int,
) -> dict[str, float | int | str]:
    """Measure one eager CPU inference batch."""
    for _ in range(LATENCY_WARMUP_RUNS):
        model(batch_tokens, batch_lengths)

    elapsed_ms = []
    for _ in range(LATENCY_REPEATS):
        start_time = time.perf_counter()
        model(batch_tokens, batch_lengths)
        elapsed_ms.append((time.perf_counter() - start_time) * 1000.0)

    ordered = sorted(elapsed_ms)
    median_ms = statistics.median(ordered)
    p95_index = math.ceil(0.95 * len(ordered)) - 1
    median_seconds = median_ms / 1000.0
    return {
        "condition": condition,
        "seed": seed,
        "batch_size": int(batch_tokens.shape[0]),
        "padded_length": int(batch_tokens.shape[1]),
        "median_ms": median_ms,
        "p95_ms": ordered[p95_index],
        "sequences_per_second": batch_tokens.shape[0] / median_seconds,
        "valid_tokens_per_second": (int(batch_lengths.sum()) / median_seconds),
    }


def _measure_latency(
    model: nn.Module,
    tokens: torch.Tensor,
    lengths: torch.Tensor,
    condition: str,
    seed: int,
) -> list[dict[str, float | int | str]]:
    """Measure eager CPU inference latency at configured batch sizes."""
    model.eval()
    with torch.inference_mode():
        return [
            _measure_batch_latency(
                model,
                tokens[:batch_size],
                lengths[:batch_size],
                condition,
                seed,
            )
            for batch_size in LATENCY_BATCH_SIZES
        ]


def _source_hashes() -> dict[str, str]:
    """Hash all implementation and data-generation sources."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/logsignature.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/variable_length_order.py"),
        Path("experiments/synthetic/phase8_comparative_evaluation.py"),
    )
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


def _summarize_runs(
    runs: list[RunRecord],
) -> dict[str, dict[str, float]]:
    """Summarize task accuracy, parameter count, and training time."""
    summary: dict[str, dict[str, float]] = {}
    condition_names = runs[0]["conditions"].keys()
    for condition_name in condition_names:
        condition_runs = [run["conditions"][condition_name] for run in runs]
        summary[condition_name] = {
            "mean_train_accuracy": statistics.mean(
                item["train_accuracy"] for item in condition_runs
            ),
            "mean_test_accuracy": statistics.mean(
                item["test_accuracy"] for item in condition_runs
            ),
            "population_std_test_accuracy": statistics.pstdev(
                item["test_accuracy"] for item in condition_runs
            ),
            "parameter_count": float(condition_runs[0]["parameter_count"]),
            "parameter_and_buffer_bytes": float(
                condition_runs[0]["parameter_and_buffer_bytes"]
            ),
            "mean_training_seconds": statistics.mean(
                item["training_seconds"] for item in condition_runs
            ),
        }
    return summary


def run_experiment() -> dict[str, object]:
    """Run paired learning and eager CPU inference comparisons."""
    previous_threads = torch.get_num_threads()
    torch.set_num_threads(1)
    try:
        runs: list[RunRecord] = []
        latency_records: list[dict[str, float | int | str]] = []
        for seed in RUN_SEEDS:
            train_split, test_split = make_dataset(seed)
            conditions: dict[str, ConditionMetrics] = {}
            for name, model in _make_models(seed).items():
                conditions[name] = _train_one(
                    model,
                    train_split,
                    test_split,
                    FEATURE_WIDTHS[name],
                )
                latency_records.extend(
                    _measure_latency(
                        model,
                        test_split.tokens,
                        test_split.lengths,
                        name,
                        seed,
                    )
                )
            runs.append(
                {
                    "seed": seed,
                    "train_sequences": int(train_split.tokens.shape[0]),
                    "test_sequences": int(test_split.tokens.shape[0]),
                    "train_valid_tokens": int(train_split.lengths.sum()),
                    "test_valid_tokens": int(test_split.lengths.sum()),
                    "conditions": conditions,
                }
            )
    finally:
        torch.set_num_threads(previous_threads)

    return {
        "experiment": "phase8_variable_length_order_comparison",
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
        "prior_art": {
            "gru": "Cho et al., 2014, arXiv:1406.1078.",
            "transformer": "Vaswani et al., 2017, arXiv:1706.03762.",
            "implementation": (
                "PyTorch nn.GRU and nn.TransformerEncoderLayer; no "
                "third-party model code was copied."
            ),
        },
        "dataset": {
            "task": "binary order classification: A occurs before B",
            "minimum_sequence_length": 8,
            "maximum_sequence_length": MAX_SEQUENCE_LENGTH,
            "train_reversal_pairs_per_seed": 1024,
            "test_reversal_pairs_per_seed": 512,
            "train_sequences_per_seed": 2048,
            "test_sequences_per_seed": 1024,
            "disjoint_reversal_pairs": True,
            "count_only_accuracy": 0.5,
        },
        "training_protocol": {
            "seeds": list(RUN_SEEDS),
            "epochs": EPOCHS,
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch": True,
            "same_train_test_splits_for_all_models": True,
            "same_examples_and_optimizer_steps": True,
            "parameter_matching": (
                "approximate; all models use 31 to 52 trainable parameters"
            ),
            "compiler": "eager",
        },
        "model_configuration": {
            "signature_depth": 2,
            "path_embedding_dim": 3,
            "e2_sketch_dimensions": [4, 8],
            "gru_embedding_dim": GRU_EMBEDDING_DIM,
            "gru_hidden_dim": GRU_HIDDEN_DIM,
            "transformer_layers": 1,
            "transformer_model_dim": TRANSFORMER_DIM,
            "transformer_heads": 1,
            "transformer_feed_forward_dim": TRANSFORMER_FEED_FORWARD_DIM,
            "transformer_position_encoding": "fixed sinusoidal",
            "transformer_causal_mask": True,
            "dropout": 0.0,
        },
        "summary": _summarize_runs(runs),
        "runs": runs,
        "latency_protocol": {
            "device": "CPU",
            "scope": "complete padded-sequence classifier forward",
            "batch_sizes": list(LATENCY_BATCH_SIZES),
            "padded_sequence_length": MAX_SEQUENCE_LENGTH,
            "warmup_runs": LATENCY_WARMUP_RUNS,
            "measurement_repeats": LATENCY_REPEATS,
            "statistics": ["median_ms", "p95_ms"],
            "compilation_included": False,
            "memory_measurement": "not measured",
            "records": latency_records,
        },
        "limitations": [
            "The order task is simple and may saturate at near-perfect "
            "accuracy.",
            "Three seeds provide limited evidence.",
            "Parameter counts are close but not identical; FLOPs are not "
            "matched.",
            "The Transformer and GRU are tiny single-layer controls, not tuned "
            "state-of-the-art baselines.",
            "No Mamba result is included because mamba_ssm, CUDA, and Intel "
            "XPU are unavailable in this environment.",
            "CPU latency is local to the recorded hardware and software.",
            "Peak activation memory, energy, and accelerator results are "
            "absent.",
        ],
    }


def main() -> None:
    """Run the comparison and write its reproducibility record."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/phase8_comparative_evaluation.json"),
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
