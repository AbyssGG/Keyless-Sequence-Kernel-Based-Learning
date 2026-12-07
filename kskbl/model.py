"""Learned token classifiers over causal sequence-kernel features."""

from __future__ import annotations

from typing import cast

import torch
from torch import nn
from torch.nn import functional as F

from kskbl.config import KSKBLConfig
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore


class _SequenceClassifierBase(nn.Module):
    """Share token lifting and readout behavior across feature cores."""

    def __init__(
        self,
        config: KSKBLConfig,
        core: nn.Module,
        feature_size: int,
    ) -> None:
        super().__init__()
        self.config = config
        self.embedding = nn.Embedding(
            config.vocab_size,
            config.embedding_dim,
            padding_idx=config.padding_idx,
        )
        self.core = core
        self.classifier = nn.Linear(feature_size, config.num_classes)

    def forward(
        self,
        token_ids: torch.Tensor,
        lengths: torch.Tensor | None = None,
    ) -> torch.Tensor:
        """Return class logits for each sequence.

        Args:
            token_ids: Integer tensor with shape [batch, length].
            lengths: Optional integer lengths with shape [batch]. Each length
                must be between one and the padded sequence width.

        Returns:
            Logits with shape [batch, num_classes].

        Raises:
            ValueError: If token IDs or sequence lengths have invalid shapes,
                dtypes, or values.
        """
        if token_ids.ndim != 2:
            raise ValueError("token_ids must have shape [batch, length].")
        if token_ids.shape[0] <= 0 or token_ids.shape[1] <= 0:
            raise ValueError("batch size and sequence length must be positive.")
        if token_ids.dtype not in (torch.int32, torch.int64):
            raise ValueError("token_ids must use an integer dtype.")

        increments = self.embedding(token_ids)
        if increments.dtype in (torch.float16, torch.bfloat16):
            increments = increments.to(dtype=torch.float32)
        if self.config.append_clock:
            clock = torch.ones_like(increments[..., :1])
            increments = torch.cat((increments, clock), dim=-1)

        if lengths is None:
            prefix_features, _ = self.core(increments)
            final_features = prefix_features[:, -1]
        else:
            if lengths.shape != (token_ids.shape[0],):
                raise ValueError("lengths must have shape [batch].")
            if lengths.dtype not in (torch.int32, torch.int64):
                raise ValueError("lengths must use an integer dtype.")
            lengths = lengths.to(device=token_ids.device, dtype=torch.long)
            if torch.any(lengths < 1) or torch.any(
                lengths > token_ids.shape[1]
            ):
                raise ValueError("lengths must be in [1, sequence length].")
            mask = torch.arange(
                token_ids.shape[1],
                device=token_ids.device,
            ).unsqueeze(0) < lengths.unsqueeze(1)
            prefix_features, _ = self.core(increments, mask=mask)
            batch_indices = torch.arange(
                token_ids.shape[0],
                device=token_ids.device,
            )
            final_features = prefix_features[batch_indices, lengths - 1]

        if final_features.dtype != self.classifier.weight.dtype:
            weight = self.classifier.weight.to(dtype=final_features.dtype)
            bias = (
                None
                if self.classifier.bias is None
                else self.classifier.bias.to(dtype=final_features.dtype)
            )
            return F.linear(final_features, weight, bias)
        return cast(torch.Tensor, self.classifier(final_features))


class KSKBLSequenceClassifier(_SequenceClassifierBase):
    """Classify sequences through truncated signature-kernel features.

    The token embedding defines path increments. An optional clock channel
    records token count. The feature inner product is positive semidefinite
    for fixed embedding parameters.

    Args:
        config: Vocabulary, feature, and classifier dimensions.
    """

    def __init__(self, config: KSKBLConfig) -> None:
        path_dim = config.embedding_dim + int(config.append_clock)
        core = TruncatedSignatureCore(
            path_dim=path_dim,
            depth=config.signature_depth,
        )
        super().__init__(config, core, core.feature_size)


class LogSignatureSequenceClassifier(_SequenceClassifierBase):
    """Classify sequences through compact step-two log-signature features.

    This is an attributed compact-feature variant. Its induced kernel differs
    from the ordinary truncated-signature kernel.

    Args:
        config: Vocabulary, feature, and classifier dimensions. The configured
            signature_depth must be two.

    Raises:
        ValueError: If signature_depth is not two.
    """

    def __init__(self, config: KSKBLConfig) -> None:
        if config.signature_depth != 2:
            raise ValueError(
                "log-signature features currently require depth 2."
            )

        path_dim = config.embedding_dim + int(config.append_clock)
        core = LogSignatureCore(path_dim=path_dim)
        super().__init__(config, core, core.feature_size)


class SelectiveTensorSketchSequenceClassifier(_SequenceClassifierBase):
    """Classify sequences with exact Lie area and sketched symmetric terms.

    The fixed TensorSketch buffers are part of the state dictionary. The
    feature map is an attributed approximation of the depth-two signature
    kernel and is PSD for every fixed buffer realization.

    Args:
        config: Vocabulary, feature, and classifier dimensions. The
            configured signature_depth must be two.
        sketch_dim: Number of TensorSketch feature coordinates.
        seed: Seed for the fixed CountSketch hashes and signs.

    Raises:
        ValueError: If signature_depth is not two or sketch_dim is invalid.
    """

    def __init__(
        self,
        config: KSKBLConfig,
        sketch_dim: int,
        seed: int = 0,
    ) -> None:
        if config.signature_depth != 2:
            raise ValueError("selective TensorSketch features require depth 2.")

        path_dim = config.embedding_dim + int(config.append_clock)
        core = SelectiveTensorSketchCore(
            path_dim=path_dim,
            sketch_dim=sketch_dim,
            seed=seed,
        )
        super().__init__(config, core, core.feature_size)
