from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetectMitigationActionExecutionStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


DetectMitigationActionExecutionStatusOrStr: TypeAlias = Annotated[
    DetectMitigationActionExecutionStatus | str, open_enum_validator(DetectMitigationActionExecutionStatus)
]
