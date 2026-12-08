from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadata(str, Enum):
    """The current state of the audit mitigation actions task."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadataOrStr: TypeAlias = Annotated[
    AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadata | str,
    open_enum_validator(AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadata),
]
