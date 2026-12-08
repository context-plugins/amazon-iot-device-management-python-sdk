from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskTypeAuditTaskMetadata(str, Enum):
    """The type of this audit. One of "ON_DEMAND_AUDIT_TASK" or "SCHEDULED_AUDIT_TASK"."""

    ON_DEMAND_AUDIT_TASK = "ON_DEMAND_AUDIT_TASK"
    SCHEDULED_AUDIT_TASK = "SCHEDULED_AUDIT_TASK"

    __str__ = str.__str__


AuditTaskTypeAuditTaskMetadataOrStr: TypeAlias = Annotated[
    AuditTaskTypeAuditTaskMetadata | str, open_enum_validator(AuditTaskTypeAuditTaskMetadata)
]
