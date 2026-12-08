from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditFindingSeverityAuditFinding(str, Enum):
    """The severity of the result (finding)."""

    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

    __str__ = str.__str__


AuditFindingSeverityAuditFindingOrStr: TypeAlias = Annotated[
    AuditFindingSeverityAuditFinding | str, open_enum_validator(AuditFindingSeverityAuditFinding)
]
