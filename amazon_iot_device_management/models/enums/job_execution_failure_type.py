from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobExecutionFailureType(str, Enum):
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"
    ALL = "ALL"

    __str__ = str.__str__


JobExecutionFailureTypeOrStr: TypeAlias = Annotated[
    JobExecutionFailureType | str, open_enum_validator(JobExecutionFailureType)
]
