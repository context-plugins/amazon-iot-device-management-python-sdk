from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponse(str, Enum):
    """The current status of the task."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponseOrStr: TypeAlias = Annotated[
    AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponse | str,
    open_enum_validator(AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponse),
]
