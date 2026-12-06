"""Train the attributed signature baseline on an order-recognition task."""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import itertools
import json
import os
import platform
import random
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch
from torch import nn

from kskbl import KSKBLConfig, KSKBLSequenceClassifier


def _make_dataset(seed: int) -> tuple[torch.Tensor, ...]:
    """Create all placements of two ordered events among three filler tokens.

    Args:
        seed: Seed used to split examples within each class.

    Returns:
        Training token IDs and labels, followed by test token IDs and labels.
    """
    sequences = sorted(set(itertools.permutations((0, 1, 2, 2, 2))))
    labeled = [
        (sequence, int(sequence.index(0) < sequence.index(1)))
        for sequence in sequences
    ]
    generator = random.Random(seed)
    train_examples = []
    test_examples = []

    for label in (0, 1):
        class_examples = [item for item in labeled if item[1] == label]
        generator.shuffle(class_examples)
        test_examples.extend(class_examples[:2])
        train_examples.extend(class_examples[2:])

    generator.shuffle(train_examples)
    generator.shuffle(test_examples)
    train_tokens, train_labels = zip(*train_examples, strict=True)
    test_tokens, test_labels = zip(*test_examples, strict=True)
    return (
        torch.tensor(train_tokens, dtype=torch.long),
        torch.tensor(train_labels, dtype=torch.long),
        torch.tensor(test_tokens, dtype=torch.long),
        torch.tensor(test_labels, dtype=torch.long),
    )


def run_experiment(seed: int) -> dict[str, object]:
    """Train and evaluate the signature classifier on held-out permutations.

    Args:
        seed: Seed for data splitting, model initialization, and training.

    Returns:
        A JSON-serializable record of the experiment configuration and result.
    """
    random.seed(seed)
    torch.manual_seed(seed)
    train_tokens, train_labels, test_tokens, test_labels = _make_dataset(seed)
    model = _build_model()
    initial_loss, final_loss = _train_model(model, train_tokens, train_labels)
    train_accuracy = _accuracy(model, train_tokens, train_labels)
    test_accuracy = _accuracy(model, test_tokens, test_labels)

    try:
        commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        commit = None
    working_tree_dirty = _working_tree_dirty()

    return {
        "experiment": "signature_feature_sequence_order",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": commit,
        "working_tree_dirty": working_tree_dirty,
        "source_sha256": _source_hashes(),
        "python_version": sys.version.split()[0],
        "pytorch_version": torch.__version__,
        "platform": platform.platform(),
        "hardware": _hardware_metadata(),
        "device": "cpu",
        "seed": seed,
        "dataset": {
            "rule": "class 1 iff token 0 occurs before token 1",
            "sequence_length": 5,
            "unique_sequences": 20,
            "train_sequences": int(train_tokens.shape[0]),
            "test_sequences": int(test_tokens.shape[0]),
        },
        "model": {
            "path_dim": 4,
            "signature_depth": 2,
            "feature_size": model.core.feature_size,
            "parameter_count": sum(
                parameter.numel() for parameter in model.parameters()
            ),
            "optimizer": "Adam",
            "learning_rate": 0.03,
            "epochs": 301,
        },
        "metrics": {
            "initial_train_loss": initial_loss,
            "final_train_loss": final_loss,
            "train_accuracy": train_accuracy,
            "test_accuracy": test_accuracy,
        },
        "scope": (
            "Small synthetic learning check for an attributed signature "
            "baseline; not a performance comparison or originality result."
        ),
    }


def _working_tree_dirty() -> bool | None:
    """Return whether Git reports tracked or untracked worktree changes."""
    try:
        status = subprocess.check_output(
            ["git", "status", "--porcelain"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return bool(status.strip())


def _source_hashes() -> dict[str, str]:
    """Hash the source files that define this model and experiment."""
    repository_root = Path(__file__).resolve().parents[2]
    source_paths = (
        Path("kskbl/__init__.py"),
        Path("kskbl/config.py"),
        Path("kskbl/core.py"),
        Path("kskbl/model.py"),
        Path("kskbl/state.py"),
        Path("experiments/synthetic/sequence_order.py"),
    )
    return {
        str(path): hashlib.sha256(
            (repository_root / path).read_bytes()
        ).hexdigest()
        for path in source_paths
    }


def _hardware_metadata() -> dict[str, object]:
    """Collect host CPU and memory details with the standard library.

    Returns:
        Available CPU and memory metadata. Unsupported values are None.
    """
    cpu_model = platform.processor() or None
    total_memory_bytes = None

    if sys.platform == "win32":
        try:
            registry = __import__("winreg")

            with registry.OpenKey(
                registry.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as registry_key:
                cpu_model = registry.QueryValueEx(
                    registry_key,
                    "ProcessorNameString",
                )[0]
        except OSError:
            pass

        # The native Windows ABI structure intentionally has no methods.
        # pylint: disable=too-few-public-methods
        class MemoryStatusEx(ctypes.Structure):
            """Windows memory status structure for GlobalMemoryStatusEx."""

            _fields_ = [
                ("dw_length", ctypes.c_ulong),
                ("dw_memory_load", ctypes.c_ulong),
                ("ull_total_phys", ctypes.c_ulonglong),
                ("ull_avail_phys", ctypes.c_ulonglong),
                ("ull_total_page_file", ctypes.c_ulonglong),
                ("ull_avail_page_file", ctypes.c_ulonglong),
                ("ull_total_virtual", ctypes.c_ulonglong),
                ("ull_avail_virtual", ctypes.c_ulonglong),
                ("ull_avail_extended_virtual", ctypes.c_ulonglong),
            ]

        memory_status = MemoryStatusEx(dw_length=ctypes.sizeof(MemoryStatusEx))
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(
            ctypes.byref(memory_status)
        ):
            total_memory_bytes = memory_status.ull_total_phys
    else:
        try:
            total_memory_bytes = os.sysconf("SC_PHYS_PAGES") * os.sysconf(
                "SC_PAGE_SIZE"
            )
        except (AttributeError, OSError, ValueError):
            pass

    return {
        "cpu_model": cpu_model,
        "logical_cpu_count": os.cpu_count(),
        "total_memory_bytes": total_memory_bytes,
        "gpu_model": None,
    }


def _build_model() -> KSKBLSequenceClassifier:
    """Create the fixed model used by the synthetic experiment."""
    return KSKBLSequenceClassifier(
        KSKBLConfig(
            vocab_size=3,
            embedding_dim=3,
            signature_depth=2,
            num_classes=2,
            append_clock=True,
        )
    )


def _train_model(
    model: KSKBLSequenceClassifier,
    train_tokens: torch.Tensor,
    train_labels: torch.Tensor,
) -> tuple[float, float]:
    """Train the classifier and return initial and final training loss."""
    optimizer = torch.optim.Adam(model.parameters(), lr=0.03)
    loss_function = nn.CrossEntropyLoss()
    initial_loss: float | None = None

    for _ in range(301):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = model(train_tokens)
        loss = loss_function(logits, train_labels)
        if initial_loss is None:
            initial_loss = float(loss.detach())
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.inference_mode():
        final_loss = float(loss_function(model(train_tokens), train_labels))
    assert initial_loss is not None
    return initial_loss, final_loss


def _accuracy(
    model: KSKBLSequenceClassifier,
    token_ids: torch.Tensor,
    labels: torch.Tensor,
) -> float:
    """Compute accuracy without recording gradients."""
    model.eval()
    with torch.inference_mode():
        logits = model(token_ids)
        return float((logits.argmax(dim=-1) == labels).float().mean())


def main() -> None:
    """Run the experiment and write its metadata and metrics as JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20261206)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/signature_order.json"),
    )
    args = parser.parse_args()

    result = run_experiment(args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
