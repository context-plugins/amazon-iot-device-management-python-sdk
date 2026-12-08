from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfidenceLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


ConfidenceLevelOrStr: TypeAlias = Annotated[ConfidenceLevel | str, open_enum_validator(ConfidenceLevel)]
