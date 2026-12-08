from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditFrequency(str, Enum):
    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    BIWEEKLY = "BIWEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


AuditFrequencyOrStr: TypeAlias = Annotated[AuditFrequency | str, open_enum_validator(AuditFrequency)]
