"""Research prototypes and attributed baselines for KSKBL.

No algorithm in this package has passed review as an original KSKBL core.
"""

from kskbl.config import KSKBLConfig
from kskbl.core import TruncatedSignatureCore
from kskbl.logsignature import LogSignatureCore, SelectiveTensorSketchCore
from kskbl.model import (
    KSKBLSequenceClassifier,
    LogSignatureSequenceClassifier,
    SelectiveTensorSketchSequenceClassifier,
)
from kskbl.state import KSKBLState, LogSignatureState

__all__ = [
    "KSKBLConfig",
    "KSKBLSequenceClassifier",
    "KSKBLState",
    "LogSignatureCore",
    "LogSignatureSequenceClassifier",
    "LogSignatureState",
    "SelectiveTensorSketchCore",
    "SelectiveTensorSketchSequenceClassifier",
    "TruncatedSignatureCore",
]
