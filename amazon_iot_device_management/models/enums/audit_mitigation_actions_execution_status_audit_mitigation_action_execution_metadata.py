from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadata(str, Enum):
    """The current status of the task being executed."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"
    SKIPPED = "SKIPPED"
    PENDING = "PENDING"

    __str__ = str.__str__


AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadataOrStr: TypeAlias = Annotated[
    AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadata | str,
    open_enum_validator(AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadata),
]
