from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetectMitigationActionsTaskStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


DetectMitigationActionsTaskStatusOrStr: TypeAlias = Annotated[
    DetectMitigationActionsTaskStatus | str, open_enum_validator(DetectMitigationActionsTaskStatus)
]
