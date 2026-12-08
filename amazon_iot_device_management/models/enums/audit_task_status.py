from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


AuditTaskStatusOrStr: TypeAlias = Annotated[AuditTaskStatus | str, open_enum_validator(AuditTaskStatus)]
