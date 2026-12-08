from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerificationStateActiveViolation(str, Enum):
    """The verification state of the violation (detect alarm)."""

    FALSE_POSITIVE = "FALSE_POSITIVE"
    BENIGN_POSITIVE = "BENIGN_POSITIVE"
    TRUE_POSITIVE = "TRUE_POSITIVE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


VerificationStateActiveViolationOrStr: TypeAlias = Annotated[
    VerificationStateActiveViolation | str, open_enum_validator(VerificationStateActiveViolation)
]
