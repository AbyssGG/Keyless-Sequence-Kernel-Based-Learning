"""Run paired synthetic checks for attributed external baselines."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import math
import platform
import random
import statistics
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import cast

import torch
from torch import nn

from experiments.synthetic.sequence_order import (
    _hardware_metadata,
    _working_tree_dirty,
)
from experiments.synthetic.variable_length_order import (
    EPOCHS,
    LEARNING_RATE,
    RUN_SEEDS,
    SequenceSplit,
    _make_models,
    make_dataset,
)

RWKV_COMMIT = "2eebb381a6160837ac45896c60d6963ef3cda929"
RETNET_COMMIT = "4d1e0e82e5adf86dd424f1463192635b73fc8efc"
AAN_COMMIT = "d838d559c2e92de336a8fbb53bbf1dbf122cf772"
WARMUP_RUNS = 5
LATENCY_REPEATS = 31
LATENCY_BATCH_SIZE = 128
CAUSAL_TOLERANCE = 1e-6


class RetNetClassifier(nn.Module):
    """Use Microsoft's RetNet decoder with a binary sequence readout."""

    def __init__(self) -> None:
        super().__init__()
        from torchscale.architecture.config import RetNetConfig  # type: ignore[import-not-found]
        from torchscale.architecture.retnet import RetNetDecoder  # type: ignore[import-not-found]

        self.embedding = nn.Embedding(5, 2, padding_idx=0)
        config = RetNetConfig(
            decoder_embed_dim=2,
            decoder_value_embed_dim=2,
            decoder_retention_heads=1,
            decoder_ffn_embed_dim=4,
            decoder_layers=1,
            vocab_size=5,
            no_output_layer=True,
            chunkwise_recurrent=False,
            dropout=0.0,
            activation_dropout=0.0,
            subln=False,
        )
        self.decoder = RetNetDecoder(
            config,
            embed_tokens=self.embedding,
        )
        self.classifier = nn.Linear(2, 2)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Return binary logits from each sequence's final valid RetNet state."""
        features, _ = self.decoder(
            token_ids,
            token_embeddings=self.embedding(token_ids),
            features_only=True,
        )
        rows = torch.arange(token_ids.shape[0], device=token_ids.device)
        final = features[rows, lengths.to(token_ids.device) - 1]
        return cast(torch.Tensor, self.classifier(final))


class AverageAttentionClassifier(nn.Module):
    """PyTorch task adapter for the author's causal AAN sublayer equations."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(5, 2, padding_idx=0)
        self.gating = nn.Linear(4, 4, bias=True)
        self.layer_norm = nn.LayerNorm(2)
        self.classifier = nn.Linear(2, 2)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Apply the causal cumulative average and two-gate AAN update."""
        embedded = self.embedding(token_ids)
        valid = torch.arange(
            token_ids.shape[1], device=token_ids.device
        ).unsqueeze(0) < lengths.to(token_ids.device).unsqueeze(1)
        counts = valid.cumsum(dim=1).clamp_min(1).unsqueeze(-1)
        averages = (embedded * valid.unsqueeze(-1)).cumsum(dim=1) / counts
        gates = self.gating(torch.cat((embedded, averages), dim=-1))
        input_gate, average_gate = gates.chunk(2, dim=-1)
        updated = embedded + (
            torch.sigmoid(input_gate) * embedded
            + torch.sigmoid(average_gate) * averages
        )
        updated = self.layer_norm(updated)
        rows = torch.arange(token_ids.shape[0], device=token_ids.device)
        final = updated[rows, lengths.to(token_ids.device) - 1]
        return cast(torch.Tensor, self.classifier(final))


class RWKVTimeMix(nn.Module):
    """Small CPU recurrence port of the RWKV-4 WKV and time-mix equations."""

    def __init__(self, width: int = 2) -> None:
        super().__init__()
        position = torch.arange(width, dtype=torch.float32) / width
        self.time_mix_key = nn.Parameter(position.reshape(1, 1, width))
        self.time_mix_value = nn.Parameter(
            (position + 0.3).reshape(1, 1, width)
        )
        self.time_mix_receptance = nn.Parameter(
            position.sqrt().reshape(1, 1, width)
        )
        decay = torch.tensor(
            [
                -5.0 + 8.0 * (index / (width - 1)) ** 0.7
                for index in range(width)
            ]
        )
        zigzag = torch.tensor(
            [((index + 1) % 3 - 1) * 0.5 for index in range(width)]
        )
        self.time_decay = nn.Parameter(decay)
        self.time_first = nn.Parameter(math.log(0.3) + zigzag)
        self.key = nn.Linear(width, width, bias=False)
        self.value = nn.Linear(width, width, bias=False)
        self.receptance = nn.Linear(width, width, bias=False)
        self.output = nn.Linear(width, width, bias=False)

    @staticmethod
    def _shift(inputs: torch.Tensor) -> torch.Tensor:
        """Shift the sequence right and use a zero initial state."""
        return torch.cat(
            (torch.zeros_like(inputs[:, :1]), inputs[:, :-1]), dim=1
        )

    def _wkv(self, key: torch.Tensor, value: torch.Tensor) -> torch.Tensor:
        """Evaluate the upstream WKV recurrence in stable log-sum-exp form."""
        batch = key.shape[0]
        decay = -torch.exp(self.time_decay).view(1, -1)
        numerator = key.new_zeros((batch, key.shape[-1]))
        denominator = key.new_zeros((batch, key.shape[-1]))
        log_scale = key.new_full((batch, key.shape[-1]), -torch.inf)
        outputs = []
        for position in range(key.shape[1]):
            current_key = key[:, position]
            current_value = value[:, position]
            output_scale = torch.maximum(
                log_scale,
                self.time_first + current_key,
            )
            old_weight = torch.exp(log_scale - output_scale)
            current_weight = torch.exp(
                self.time_first + current_key - output_scale
            )
            outputs.append(
                (old_weight * numerator + current_weight * current_value)
                / (old_weight * denominator + current_weight)
            )

            next_scale = torch.maximum(decay + log_scale, current_key)
            old_state_weight = torch.exp(decay + log_scale - next_scale)
            current_state_weight = torch.exp(current_key - next_scale)
            numerator = (
                old_state_weight * numerator
                + current_state_weight * current_value
            )
            denominator = old_state_weight * denominator + current_state_weight
            log_scale = next_scale
        return torch.stack(outputs, dim=1)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        """Apply per-channel time mixing and the normalized WKV state."""
        previous = self._shift(inputs)
        mixed_key = inputs * self.time_mix_key + previous * (
            1.0 - self.time_mix_key
        )
        mixed_value = inputs * self.time_mix_value + previous * (
            1.0 - self.time_mix_value
        )
        mixed_receptance = inputs * self.time_mix_receptance + previous * (
            1.0 - self.time_mix_receptance
        )
        key = self.key(mixed_key)
        value = self.value(mixed_value)
        receptance = torch.sigmoid(self.receptance(mixed_receptance))
        return cast(
            torch.Tensor,
            self.output(receptance * self._wkv(key, value)),
        )


class RWKVChannelMix(nn.Module):
    """Small CPU port of the RWKV-4 squared-ReLU channel mixer."""

    def __init__(self, width: int = 2) -> None:
        super().__init__()
        position = torch.arange(width, dtype=torch.float32) / width
        self.time_mix_key = nn.Parameter(position.reshape(1, 1, width))
        self.time_mix_receptance = nn.Parameter(position.reshape(1, 1, width))
        self.key = nn.Linear(width, 4 * width, bias=False)
        self.value = nn.Linear(4 * width, width, bias=False)
        self.receptance = nn.Linear(width, width, bias=False)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        """Apply the causal shifted channel-mixing update."""
        previous = RWKVTimeMix._shift(inputs)
        mixed_key = inputs * self.time_mix_key + previous * (
            1.0 - self.time_mix_key
        )
        mixed_receptance = inputs * self.time_mix_receptance + previous * (
            1.0 - self.time_mix_receptance
        )
        activated = torch.relu(self.key(mixed_key)).square()
        return cast(
            torch.Tensor,
            torch.sigmoid(self.receptance(mixed_receptance))
            * self.value(activated),
        )


class RWKVBlock(nn.Module):
    """One RWKV-4 time-mix / channel-mix residual block."""

    def __init__(self) -> None:
        super().__init__()
        self.input_norm = nn.LayerNorm(2)
        self.time_norm = nn.LayerNorm(2)
        self.channel_norm = nn.LayerNorm(2)
        self.time_mix = RWKVTimeMix()
        self.channel_mix = RWKVChannelMix()

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        """Apply the two residual sublayers in causal sequence order."""
        inputs = self.input_norm(inputs)
        inputs = inputs + cast(
            torch.Tensor,
            self.time_mix(self.time_norm(inputs)),
        )
        return inputs + cast(
            torch.Tensor,
            self.channel_mix(self.channel_norm(inputs)),
        )


class RWKV4Classifier(nn.Module):
    """Classify from a one-block RWKV-4-style recurrent representation."""

    def __init__(self) -> None:
        super().__init__()
        self.embedding = nn.Embedding(5, 2, padding_idx=0)
        self.block = RWKVBlock()
        self.classifier = nn.Linear(2, 2)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor,
    ) -> torch.Tensor:
        """Return class logits from each final valid recurrent output."""
        outputs = self.block(self.embedding(token_ids))
        rows = torch.arange(token_ids.shape[0], device=token_ids.device)
        final = outputs[rows, lengths.to(token_ids.device) - 1]
        return cast(torch.Tensor, self.classifier(final))


def _git_revision() -> str | None:
    """Return the current repository revision if Git is available."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _source_hashes(project_root: Path) -> dict[str, str]:
    """Hash the local implementation and model files used by this run."""
    source_files = (
        "experiments/synthetic/attributed_baseline_comparison.py",
        "experiments/synthetic/sequence_order.py",
        "experiments/synthetic/variable_length_order.py",
        "kskbl/config.py",
        "kskbl/core.py",
        "kskbl/logsignature.py",
        "kskbl/model.py",
        "kskbl/state.py",
    )
    return {
        name: hashlib.sha256((project_root / name).read_bytes()).hexdigest()
        for name in source_files
    }


def _upstream_hashes(
    torchscale_path: Path,
    rwkv_path: Path,
    aan_path: Path,
) -> dict[str, dict[str, str]]:
    """Hash the exact upstream code and license files reviewed for each port."""
    paths = {
        "rwkv": (
            (rwkv_path, "RWKV-v4/src/model.py"),
            (rwkv_path, "RWKV-v4/cuda/wkv_cuda.cu"),
            (rwkv_path, "LICENSE"),
        ),
        "retnet": (
            (torchscale_path, "torchscale/architecture/retnet.py"),
            (torchscale_path, "torchscale/component/multiscale_retention.py"),
            (torchscale_path, "torchscale/architecture/config.py"),
            (torchscale_path, "torchscale/architecture/decoder.py"),
            (torchscale_path, "setup.py"),
            (torchscale_path, "LICENSE"),
        ),
        "average_attention": (
            (aan_path, "code/thumt/models/transformer.py"),
            (aan_path, "LICENSE"),
        ),
    }
    return {
        name: {
            relative: hashlib.sha256((root / relative).read_bytes()).hexdigest()
            for root, relative in source_paths
        }
        for name, source_paths in paths.items()
    }


def _revision_at(path: Path) -> str:
    """Return the checked-out upstream Git commit."""
    return subprocess.check_output(
        ["git", "-C", str(path), "rev-parse", "HEAD"],
        text=True,
    ).strip()


def _canonical_split(
    split: SequenceSplit,
) -> dict[str, list[int] | list[list[int]]]:
    """Return a JSON-safe canonical representation of a frozen data split."""
    return {
        "tokens": split.tokens.tolist(),
        "labels": split.labels.tolist(),
        "lengths": split.lengths.tolist(),
    }


def _split_hash(train: SequenceSplit, test: SequenceSplit) -> str:
    """Hash both train and test examples in a stable JSON serialization."""
    payload = {
        "train": _canonical_split(train),
        "test": _canonical_split(test),
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _process_working_set_bytes() -> int | None:
    """Measure current process working set on Windows using the Win32 API."""
    if sys.platform != "win32":
        return None

    import ctypes
    from ctypes import wintypes

    class ProcessMemoryCounters(ctypes.Structure):
        """Subset of PROCESS_MEMORY_COUNTERS used for working-set size."""

        _fields_ = [
            ("cb", wintypes.DWORD),
            ("PageFaultCount", wintypes.DWORD),
            ("PeakWorkingSetSize", ctypes.c_size_t),
            ("WorkingSetSize", ctypes.c_size_t),
            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
            ("PagefileUsage", ctypes.c_size_t),
            ("PeakPagefileUsage", ctypes.c_size_t),
        ]

    counters = ProcessMemoryCounters()
    counters.cb = ctypes.sizeof(ProcessMemoryCounters)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    get_current_process = kernel32.GetCurrentProcess
    get_current_process.restype = wintypes.HANDLE
    get_process_memory_info = psapi.GetProcessMemoryInfo
    get_process_memory_info.argtypes = (
        wintypes.HANDLE,
        ctypes.POINTER(ProcessMemoryCounters),
        wintypes.DWORD,
    )
    get_process_memory_info.restype = wintypes.BOOL
    success = get_process_memory_info(
        get_current_process(),
        ctypes.byref(counters),
        counters.cb,
    )
    return int(counters.WorkingSetSize) if success else None


def _nvidia_smi_inventory() -> list[str] | None:
    """Return NVIDIA devices visible to the driver even if Torch is CPU-only."""
    try:
        output = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total,driver_version",
                "--format=csv,noheader",
            ],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return [line.strip() for line in output.splitlines() if line.strip()]


def _make_model(name: str, seed: int) -> nn.Module:
    """Initialize a condition reproducibly for the requested seed."""
    random.seed(seed)
    torch.manual_seed(seed)
    if name == "kskbl_signature":
        return _make_models(seed)["signature"]
    if name == "rwkv4_port":
        return RWKV4Classifier()
    if name == "retnet_torchscale":
        return RetNetClassifier()
    if name == "aan_equation_port":
        return AverageAttentionClassifier()
    raise ValueError(f"unknown comparison condition: {name}")


def _model_forward(
    model: nn.Module,
    tokens: torch.Tensor,
    lengths: torch.Tensor,
) -> torch.Tensor:
    """Call KSKBL's optional-length API or an external task adapter."""
    return cast(torch.Tensor, model(tokens, lengths))


def _verify_causality(
    model: nn.Module,
    split: SequenceSplit,
) -> dict[str, object]:
    """Ensure a changed suffix cannot change a sequence's valid-prefix logit."""
    original = split.tokens[:4].clone()
    lengths = torch.tensor([8, 12, 16, 20], dtype=torch.long)
    alternate = original.clone()
    for row, length in enumerate(lengths.tolist()):
        alternate[row, length:] = 4 if row % 2 == 0 else 3

    model.eval()
    with torch.inference_mode():
        expected = _model_forward(model, original, lengths)
        actual = _model_forward(model, alternate, lengths)
    maximum_error = float((expected - actual).abs().max())
    return {
        "passed": maximum_error <= CAUSAL_TOLERANCE,
        "maximum_logit_difference": maximum_error,
        "tolerance": CAUSAL_TOLERANCE,
    }


def _fit_condition(
    model: nn.Module,
    train: SequenceSplit,
    test: SequenceSplit,
) -> dict[str, object]:
    """Train one condition and measure quality, gradients, speed, and memory."""
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    loss_function = nn.CrossEntropyLoss()
    initial_loss: float | None = None
    rss_start = _process_working_set_bytes()
    if rss_start is None:
        raise RuntimeError("process working-set measurement is unavailable")
    peak_rss = rss_start
    start = time.perf_counter()
    gradient_values_finite = True

    for epoch in range(EPOCHS):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = _model_forward(model, train.tokens, train.lengths)
        loss = loss_function(logits, train.labels)
        if initial_loss is None:
            initial_loss = float(loss.detach())
        if not bool(torch.isfinite(loss)):
            raise FloatingPointError(
                f"non-finite training loss at update {epoch}"
            )
        loss.backward()
        gradient_values_finite = all(
            parameter.grad is None or bool(torch.isfinite(parameter.grad).all())
            for parameter in model.parameters()
        )
        if not gradient_values_finite:
            raise FloatingPointError(f"non-finite gradient at update {epoch}")
        optimizer.step()
        rss = _process_working_set_bytes()
        if rss is None:
            raise RuntimeError("process working-set measurement failed mid-run")
        peak_rss = max(peak_rss, rss)

    training_seconds = time.perf_counter() - start
    model.eval()
    with torch.inference_mode():
        train_logits = _model_forward(model, train.tokens, train.lengths)
        test_logits = _model_forward(model, test.tokens, test.lengths)
        final_train_loss = float(loss_function(train_logits, train.labels))
        test_loss = float(loss_function(test_logits, test.labels))
        train_accuracy = float(
            (train_logits.argmax(dim=-1) == train.labels).float().mean()
        )
        test_accuracy = float(
            (test_logits.argmax(dim=-1) == test.labels).float().mean()
        )
        test_batch_tokens = test.tokens[:LATENCY_BATCH_SIZE]
        test_batch_lengths = test.lengths[:LATENCY_BATCH_SIZE]
        for _ in range(WARMUP_RUNS):
            _model_forward(model, test_batch_tokens, test_batch_lengths)
        latency_samples_ms = []
        for _ in range(LATENCY_REPEATS):
            latency_start = time.perf_counter()
            _model_forward(model, test_batch_tokens, test_batch_lengths)
            latency_samples_ms.append(
                (time.perf_counter() - latency_start) * 1000
            )

    sorted_latency = sorted(latency_samples_ms)
    p95_index = max(0, math.ceil(0.95 * len(sorted_latency)) - 1)
    parameter_count = sum(parameter.numel() for parameter in model.parameters())
    parameter_bytes = sum(
        parameter.numel() * parameter.element_size()
        for parameter in model.parameters()
    )
    return {
        "initial_train_loss": initial_loss,
        "final_train_loss": final_train_loss,
        "test_loss": test_loss,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "optimizer_updates": EPOCHS,
        "parameter_count": parameter_count,
        "parameter_bytes_fp32": parameter_bytes,
        "gradient_values_finite": gradient_values_finite,
        "training_seconds": training_seconds,
        "train_sequences_per_second": EPOCHS
        * len(train.labels)
        / training_seconds,
        "train_valid_tokens_per_second": (
            EPOCHS * int(train.lengths.sum()) / training_seconds
        ),
        "inference_batch_size": int(test_batch_tokens.shape[0]),
        "padded_length": int(test_batch_tokens.shape[1]),
        "inference_warmup_runs": WARMUP_RUNS,
        "inference_latency_samples_ms": latency_samples_ms,
        "inference_latency_median_ms": statistics.median(latency_samples_ms),
        "inference_latency_p95_ms": sorted_latency[p95_index],
        "process_working_set_start_bytes": rss_start,
        "process_working_set_peak_sampled_bytes": peak_rss,
        "memory_measurement_scope": (
            "Process-wide sampled working set; Python/PyTorch allocator and "
            "previous conditions are included. Not a model-only peak."
        ),
    }


def _summarize(
    results: list[dict[str, object]],
    condition_name: str,
) -> dict[str, float]:
    """Summarize selected per-seed held-out outcomes."""
    accuracies = [
        cast(
            float,
            cast(dict[str, dict[str, object]], item["conditions"])[
                condition_name
            ]["test_accuracy"],
        )
        for item in results
    ]
    losses = [
        cast(
            float,
            cast(dict[str, dict[str, object]], item["conditions"])[
                condition_name
            ]["test_loss"],
        )
        for item in results
    ]
    return {
        "mean_test_accuracy": statistics.mean(accuracies),
        "population_std_test_accuracy": statistics.pstdev(accuracies),
        "mean_test_loss": statistics.mean(losses),
        "population_std_test_loss": statistics.pstdev(losses),
    }


def run_experiment(
    torchscale_path: Path,
    rwkv_path: Path,
    aan_path: Path,
    output_dir: Path,
    command: list[str],
) -> dict[str, object]:
    """Execute all frozen conditions on paired dataset splits."""
    project_root = Path(__file__).resolve().parents[2]
    working_tree_dirty_at_start = _working_tree_dirty()
    output_dir = output_dir.resolve()
    sys.path.insert(0, str(torchscale_path))
    revisions = {
        "rwkv": _revision_at(rwkv_path),
        "retnet": _revision_at(torchscale_path),
        "average_attention": _revision_at(aan_path),
    }
    expected_revisions = {
        "rwkv": RWKV_COMMIT,
        "retnet": RETNET_COMMIT,
        "average_attention": AAN_COMMIT,
    }
    if revisions != expected_revisions:
        raise ValueError(
            "upstream checkout does not match frozen revisions: "
            f"expected={expected_revisions}, actual={revisions}"
        )

    torch.set_num_threads(1)
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_split_dir = output_dir / "paired-sequence-order-splits"
    raw_split_dir.mkdir(parents=True, exist_ok=True)
    run_records = []
    conditions = (
        "kskbl_signature",
        "rwkv4_port",
        "retnet_torchscale",
        "aan_equation_port",
    )

    for seed in RUN_SEEDS:
        train, test = make_dataset(seed)
        split_payload = {
            "seed": seed,
            "train": _canonical_split(train),
            "test": _canonical_split(test),
            "sha256": _split_hash(train, test),
        }
        split_path = raw_split_dir / f"seed-{seed}.json"
        split_path.write_text(
            json.dumps(split_payload, indent=2) + "\n",
            encoding="utf-8",
        )

        condition_results: dict[str, dict[str, object]] = {}
        for condition in conditions:
            try:
                model = _make_model(condition, seed)
                causal = _verify_causality(model, test)
                metrics = _fit_condition(model, train, test)
                metrics["causality"] = causal
                metrics["status"] = "PASS" if causal["passed"] else "FAIL"
                condition_results[condition] = metrics
                del model
            except Exception as error:  # preserve a failed baseline run
                condition_results[condition] = {
                    "status": "FAIL",
                    "exception": repr(error),
                    "traceback": traceback.format_exc(),
                }

        run_records.append(
            {
                "seed": seed,
                "train_sequences": int(train.tokens.shape[0]),
                "test_sequences": int(test.tokens.shape[0]),
                "train_valid_tokens": int(train.lengths.sum()),
                "test_valid_tokens": int(test.lengths.sum()),
                "split_sha256": split_payload["sha256"],
                "conditions": condition_results,
            }
        )

    common_record: dict[str, object] = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_revision(),
        "branch": subprocess.check_output(
            ["git", "branch", "--show-current"], text=True
        ).strip(),
        "working_tree_dirty_at_start": working_tree_dirty_at_start,
        "command": command,
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": {
            **_hardware_metadata(),
            "nvidia_smi_devices": _nvidia_smi_inventory(),
        },
        "device": "cpu",
        "cuda_available_in_pytorch": torch.cuda.is_available(),
        "torch_num_threads": torch.get_num_threads(),
        "random_seeds": list(RUN_SEEDS),
        "dataset": {
            "rule": "class 1 iff token 1 occurs before token 2",
            "minimum_length": 8,
            "maximum_length": 24,
            "train_sequences_per_seed": 2048,
            "test_sequences_per_seed": 1024,
            "train_split_method": "unique reversal pairs",
            "test_split_method": "disjoint unique reversal pairs",
            "raw_split_directory": str(raw_split_dir.relative_to(project_root)),
        },
        "training": {
            "optimizer": "Adam",
            "learning_rate": LEARNING_RATE,
            "full_batch": True,
            "updates_per_seed_condition": EPOCHS,
            "test_set_used_for_tuning": False,
        },
        "source_sha256": _source_hashes(project_root),
        "upstream": {
            "rwkv": {
                "repository": "https://github.com/BlinkDL/RWKV-LM",
                "commit": revisions["rwkv"],
                "architecture": "RWKV-4",
                "license": "Apache-2.0",
                "execution_scope": "Local differentiable CPU reference port; upstream CUDA kernel not executed.",
            },
            "retnet": {
                "repository": "https://github.com/microsoft/torchscale",
                "commit": revisions["retnet"],
                "architecture": "RetNetDecoder",
                "license": "MIT",
                "execution_scope": "Pinned upstream TorchScale model with local classifier adapter.",
            },
            "average_attention": {
                "repository": "https://github.com/bzhangGo/transformer-aan",
                "commit": revisions["average_attention"],
                "architecture": "Average Attention Network",
                "license": "BSD-3-Clause",
                "execution_scope": "Local PyTorch equation port; upstream TF1 translation package not executed.",
            },
            "source_sha256": _upstream_hashes(
                torchscale_path,
                rwkv_path,
                aan_path,
            ),
        },
        "environment_packages": {
            name: importlib.metadata.version(name)
            for name in ("fairscale", "timm", "einops")
        },
        "model_configurations": {
            "kskbl_signature": {
                "embedding_dim": 3,
                "signature_depth": 2,
                "append_clock": False,
                "feature_size": 13,
            },
            "rwkv4_port": {"width": 2, "blocks": 1, "channel_width": 8},
            "retnet_torchscale": {
                "decoder_embed_dim": 2,
                "decoder_value_embed_dim": 2,
                "decoder_retention_heads": 1,
                "decoder_ffn_embed_dim": 4,
                "decoder_layers": 1,
            },
            "aan_equation_port": {
                "width": 2,
                "layers": 1,
                "feed_forward_sub_layer": False,
                "translation_cross_attention": False,
            },
        },
        "timing": {
            "inference_batch_size": LATENCY_BATCH_SIZE,
            "padded_length": 24,
            "warmup_runs": WARMUP_RUNS,
            "repeated_samples": LATENCY_REPEATS,
            "latency_scope": "Host wall-clock CPU time, synchronization not applicable.",
        },
        "runs": run_records,
        "summary": {
            condition: _summarize(run_records, condition)
            for condition in conditions
        },
        "interpretation": (
            "PASS denotes protocol execution and finite/causal checks. "
            "Model parameter counts are not equal, no hyperparameter search "
            "was conducted, and the result is limited to this synthetic "
            "task, tiny configurations, CPU PyTorch, and three seeds. "
            "Process working-set samples include the Python process and "
            "allocator retention and are not model-only peak memory. "
            "The RWKV and AAN results measure local CPU equation ports, not "
            "upstream CUDA/legacy TensorFlow performance."
        ),
    }

    files = {
        "rwkv": ("TG-P07", "rwkv.json", "rwkv4_port"),
        "retnet": ("TG-P08", "retnet.json", "retnet_torchscale"),
        "average_attention": (
            "TG-P09",
            "average_attention.json",
            "aan_equation_port",
        ),
    }
    for baseline, (test_id, filename, condition) in files.items():
        record = {
            "test_id": test_id,
            "status": (
                "PASS"
                if all(
                    cast(dict[str, dict[str, object]], run["conditions"])[
                        condition
                    ]["status"]
                    == "PASS"
                    for run in run_records
                )
                else "FAIL"
            ),
            "baseline": baseline,
            "common": common_record,
            "condition": condition,
            "paired_comparison_condition": "kskbl_signature",
        }
        (output_dir / filename).write_text(
            json.dumps(record, indent=2) + "\n",
            encoding="utf-8",
        )

    return common_record


def main() -> None:
    """Parse pinned upstream paths, execute, and print the run record."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--torchscale-path", type=Path, required=True)
    parser.add_argument(
        "--rwkv-path",
        type=Path,
        default=Path.home()
        / "AppData/Local/Temp/kskbl-upstream-review/RWKV-LM",
    )
    parser.add_argument(
        "--aan-path",
        type=Path,
        default=Path.home()
        / "AppData/Local/Temp/kskbl-upstream-review/transformer-aan",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results/test_gaps/baselines"),
    )
    args = parser.parse_args()
    command = [
        "$env:PYTHONPATH = Join-Path $env:TEMP 'kskbl-upstream-review/torchscale'",
        ".\\.venv\\Scripts\\python.exe -m "
        "experiments.synthetic.attributed_baseline_comparison "
        "--torchscale-path (Join-Path $env:TEMP 'kskbl-upstream-review/torchscale') "
        "--rwkv-path (Join-Path $env:TEMP 'kskbl-upstream-review/RWKV-LM') "
        "--aan-path (Join-Path $env:TEMP 'kskbl-upstream-review/transformer-aan') "
        "--output-dir results/test_gaps/baselines",
    ]
    result = run_experiment(
        torchscale_path=args.torchscale_path.resolve(),
        rwkv_path=args.rwkv_path.resolve(),
        aan_path=args.aan_path.resolve(),
        output_dir=args.output_dir,
        command=command,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
