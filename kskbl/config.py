"""Configuration for the attributed signature-kernel prototype."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class KSKBLConfig:
    """Configuration for a small signature-feature sequence classifier.

    Attributes:
        vocab_size: Number of input token IDs.
        embedding_dim: Width of the learned path increment before the clock
            channel is appended.
        signature_depth: Maximum iterated-integral level.
        num_classes: Number of sequence classes.
        padding_idx: Optional token ID whose embedding is fixed to zero.
        append_clock: Whether to append one unit of elapsed time per valid
            token to each path increment.
    """

    vocab_size: int
    embedding_dim: int
    signature_depth: int
    num_classes: int
    padding_idx: int | None = None
    append_clock: bool = True

    def __post_init__(self) -> None:
        """Validate dimensions and token IDs."""
        if self.vocab_size <= 0:
            raise ValueError("vocab_size must be positive.")
        if self.embedding_dim <= 0:
            raise ValueError("embedding_dim must be positive.")
        if self.signature_depth <= 0:
            raise ValueError("signature_depth must be positive.")
        if self.num_classes <= 1:
            raise ValueError("num_classes must be greater than one.")
        if self.padding_idx is not None and not (
            0 <= self.padding_idx < self.vocab_size
        ):
            raise ValueError("padding_idx must be a valid token ID.")
