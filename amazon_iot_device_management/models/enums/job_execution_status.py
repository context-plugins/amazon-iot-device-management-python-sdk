from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobExecutionStatus(str, Enum):
    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    REJECTED = "REJECTED"
    REMOVED = "REMOVED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


JobExecutionStatusOrStr: TypeAlias = Annotated[JobExecutionStatus | str, open_enum_validator(JobExecutionStatus)]
