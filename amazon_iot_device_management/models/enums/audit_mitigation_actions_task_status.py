from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditMitigationActionsTaskStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditMitigationActionsTaskStatusOrStr: TypeAlias = Annotated[
    AuditMitigationActionsTaskStatus | str, open_enum_validator(AuditMitigationActionsTaskStatus)
]
