from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AwsJobAbortCriteriaFailureType(str, Enum):
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"
    ALL = "ALL"

    __str__ = str.__str__


AwsJobAbortCriteriaFailureTypeOrStr: TypeAlias = Annotated[
    AwsJobAbortCriteriaFailureType | str, open_enum_validator(AwsJobAbortCriteriaFailureType)
]
