from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskStatusDescribeAuditTaskResponse(str, Enum):
    """The status of the audit: one of "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED"."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditTaskStatusDescribeAuditTaskResponseOrStr: TypeAlias = Annotated[
    AuditTaskStatusDescribeAuditTaskResponse | str, open_enum_validator(AuditTaskStatusDescribeAuditTaskResponse)
]
