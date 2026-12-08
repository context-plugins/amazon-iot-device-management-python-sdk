from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditMitigationActionsExecutionStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"
    SKIPPED = "SKIPPED"
    PENDING = "PENDING"

    __str__ = str.__str__


AuditMitigationActionsExecutionStatusOrStr: TypeAlias = Annotated[
    AuditMitigationActionsExecutionStatus | str, open_enum_validator(AuditMitigationActionsExecutionStatus)
]
