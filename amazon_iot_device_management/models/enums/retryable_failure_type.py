from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetryableFailureType(str, Enum):
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    ALL = "ALL"

    __str__ = str.__str__


RetryableFailureTypeOrStr: TypeAlias = Annotated[RetryableFailureType | str, open_enum_validator(RetryableFailureType)]
