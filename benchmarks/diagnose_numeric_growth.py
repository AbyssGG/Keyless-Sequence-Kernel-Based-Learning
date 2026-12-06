"""Explore horizon-wise float32 error after a TG-C04 tolerance failure."""

from __future__ import annotations

import itertools
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch

from experiments.synthetic.recursive_signature3_tensorsketch import (
    RecursiveSignature3TensorSketch,
)
from experiments.synthetic.run_artifacts import git_metadata, source_hashes
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore


def _tensor_sketch_dense_level(
    values: torch.Tensor,
    core: RecursiveSignature3TensorSketch,
) -> torch.Tensor:
    """Directly hash the tiny dense [batch, D, D, D] tensor."""
    batch, path_dim, _, _ = values.shape
    hashes = core.hash_vectors
    signs = core.sign_vectors
    result = values.new_zeros(batch, core.sketch_dim)
    for first, second, third in itertools.product(range(path_dim), repeat=3):
        bucket = (
            int(
                (hashes[0][first] + hashes[1][second] + hashes[2][third]).item()
            )
            % core.sketch_dim
        )
        sign = signs[0][first] * signs[1][second] * signs[2][third]
        result[:, bucket] += sign * values[:, first, second, third]
    return result


def _relative_error(actual: torch.Tensor, reference: torch.Tensor) -> float:
    delta = (actual.double() - reference.double()).abs()
    scale = reference.double().abs().clamp_min(1e-12)
    return float((delta / scale).max().item())


def _flatten_state(state: object) -> torch.Tensor:
    if hasattr(state, "levels"):
        tensors = list(state.levels)
    elif hasattr(state, "level_zero"):
        tensors = [
            state.level_zero,
            state.level_one,
            state.level_two.reshape(state.level_two.shape[0], -1),
            state.level_three_sketch,
        ]
    elif hasattr(state, "first_level"):
        tensors = [state.first_level, state.second_level]
    else:
        raise TypeError(f"Unsupported state: {type(state).__name__}")
    return torch.cat(
        [value.reshape(value.shape[0], -1) for value in tensors], dim=-1
    )


def _make_core(name: str, dtype: torch.dtype, seed: int) -> torch.nn.Module:
    if name == "signature":
        core = TruncatedSignatureCore(path_dim=3, depth=3)
    elif name == "log_signature":
        core = LogSignatureCore(path_dim=3)
    elif name == "e2":
        core = SelectiveTensorSketchCore(path_dim=3, sketch_dim=16, seed=seed)
    else:
        core = RecursiveSignature3TensorSketch(
            path_dim=3, sketch_dim=16, seed=seed
        )
    return core.to(dtype=dtype)


def main() -> None:
    torch.set_num_threads(1)
    records = []
    horizons = (8, 32, 64, 128, 256)
    cases = (
        (1.0, "random"),
        (100.0, "random"),
        (1.0, "alternating"),
        (100.0, "alternating"),
    )
    for core_index, name in enumerate(
        ("signature", "log_signature", "e2", "e4")
    ):
        for scale, pattern in cases:
            seed = 20261400 + core_index * 31 + int(scale)
            generator = torch.Generator(device="cpu").manual_seed(seed)
            base = torch.randn(1, max(horizons), 3, generator=generator)
            if pattern == "alternating":
                signs = torch.where(
                    torch.arange(max(horizons)) % 2 == 0, 1.0, -1.0
                ).reshape(1, max(horizons), 1)
                base = base * signs
            for length in horizons:
                inputs32 = base[:, :length] * scale
                inputs64 = inputs32.double()
                core32 = _make_core(name, torch.float32, seed)
                core64 = _make_core(name, torch.float64, seed)
                features32, state32 = core32(inputs32)
                features64, state64 = core64(inputs64)
                flat32 = _flatten_state(state32)
                flat64 = _flatten_state(state64)
                record = {
                    "core": name,
                    "seed": seed,
                    "path_dimension": 3,
                    "sequence_length": length,
                    "scale": scale,
                    "pattern": pattern,
                    "feature_max_absolute_error": float(
                        (features32[:, -1].double() - features64[:, -1])
                        .abs()
                        .max()
                        .item()
                    ),
                    "feature_max_relative_error": _relative_error(
                        features32[:, -1], features64[:, -1]
                    ),
                    "state_max_absolute_error": float(
                        (flat32.double() - flat64).abs().max().item()
                    ),
                    "state_max_relative_error": _relative_error(flat32, flat64),
                }
                if name == "e4":
                    dense32 = TruncatedSignatureCore(path_dim=3, depth=3).to(
                        dtype=torch.float32
                    )
                    dense64 = TruncatedSignatureCore(path_dim=3, depth=3).to(
                        dtype=torch.float64
                    )
                    _, dense_state32 = dense32(inputs32)
                    _, dense_state64 = dense64(inputs64)
                    direct32 = _tensor_sketch_dense_level(
                        dense_state32.levels[3].reshape(1, 3, 3, 3),
                        core32,
                    )
                    direct64 = _tensor_sketch_dense_level(
                        dense_state64.levels[3].reshape(1, 3, 3, 3),
                        core64,
                    )
                    record["e4_dense_projection_error_float32"] = float(
                        (
                            state32.level_three_sketch.double()
                            - direct32.double()
                        )
                        .abs()
                        .max()
                        .item()
                    )
                    record["e4_dense_projection_error_float64"] = float(
                        (state64.level_three_sketch - direct64)
                        .abs()
                        .max()
                        .item()
                    )
                records.append(record)
    commit, dirty = git_metadata()
    payload = {
        "experiment": "tg_c04_exploratory_error_growth",
        "record_type": "post-test exploratory diagnostic",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": commit,
        "working_tree_dirty": dirty,
        "command": (
            f'"{sys.executable}" -m benchmarks.diagnose_numeric_growth'
        ),
        "hardware": {
            "platform": platform.platform(),
            "processor": platform.processor(),
            "python": sys.version,
            "torch": torch.__version__,
            "device": "cpu",
            "intraop_threads": torch.get_num_threads(),
        },
        "protocol": (
            "research/protocols/TG-C04_NUMERICAL_STRESS_DIAGNOSTIC.md"
        ),
        "source_sha256": source_hashes(
            (
                Path("benchmarks/diagnose_numeric_growth.py"),
                Path("kskbl/core.py"),
                Path("kskbl/logsignature.py"),
                Path(
                    "experiments/synthetic/recursive_signature3_tensorsketch.py"
                ),
            )
        ),
        "records": records,
        "limitations": [
            "Exploratory only; does not replace frozen TG-C04 results.",
            "Only path dimension 3 and the stated horizons/scales are covered.",
        ],
    }
    output = Path("results/test_gaps/TG-C04-error-growth-diagnostic.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
