from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditFrequencyDescribeScheduledAuditResponse(str, Enum):
    """How often the scheduled audit takes place, either one of <code>DAILY</code>, <code>WEEKLY</code>,
    <code>BIWEEKLY</code>, or <code>MONTHLY</code>. The start time of each audit is determined by the system."""

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    BIWEEKLY = "BIWEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


AuditFrequencyDescribeScheduledAuditResponseOrStr: TypeAlias = Annotated[
    AuditFrequencyDescribeScheduledAuditResponse | str,
    open_enum_validator(AuditFrequencyDescribeScheduledAuditResponse),
]
