from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditFindingSeverity(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

    __str__ = str.__str__


AuditFindingSeverityOrStr: TypeAlias = Annotated[AuditFindingSeverity | str, open_enum_validator(AuditFindingSeverity)]
