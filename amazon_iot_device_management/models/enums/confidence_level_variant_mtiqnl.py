from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfidenceLevelVariantMtiqnl(str, Enum):
    """The sensitivity of anomalous behavior evaluation. Can be <code>Low</code>, <code>Medium</code>, or
    <code>High</code>."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


ConfidenceLevelVariantMtiqnlOrStr: TypeAlias = Annotated[
    ConfidenceLevelVariantMtiqnl | str, open_enum_validator(ConfidenceLevelVariantMtiqnl)
]
