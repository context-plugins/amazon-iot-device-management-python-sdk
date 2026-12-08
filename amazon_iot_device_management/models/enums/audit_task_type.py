from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditTaskType(str, Enum):
    ON_DEMAND_AUDIT_TASK = "ON_DEMAND_AUDIT_TASK"
    SCHEDULED_AUDIT_TASK = "SCHEDULED_AUDIT_TASK"

    __str__ = str.__str__


AuditTaskTypeOrStr: TypeAlias = Annotated[AuditTaskType | str, open_enum_validator(AuditTaskType)]
