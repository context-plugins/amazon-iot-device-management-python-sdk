from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskStatusAuditTaskMetadata(str, Enum):
    """The status of this audit. One of "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED"."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditTaskStatusAuditTaskMetadataOrStr: TypeAlias = Annotated[
    AuditTaskStatusAuditTaskMetadata | str, open_enum_validator(AuditTaskStatusAuditTaskMetadata)
]
