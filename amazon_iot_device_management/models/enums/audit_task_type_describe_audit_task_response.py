from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskTypeDescribeAuditTaskResponse(str, Enum):
    """The type of audit: "ON_DEMAND_AUDIT_TASK" or "SCHEDULED_AUDIT_TASK"."""

    ON_DEMAND_AUDIT_TASK = "ON_DEMAND_AUDIT_TASK"
    SCHEDULED_AUDIT_TASK = "SCHEDULED_AUDIT_TASK"

    __str__ = str.__str__


AuditTaskTypeDescribeAuditTaskResponseOrStr: TypeAlias = Annotated[
    AuditTaskTypeDescribeAuditTaskResponse | str, open_enum_validator(AuditTaskTypeDescribeAuditTaskResponse)
]
