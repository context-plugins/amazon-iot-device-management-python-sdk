from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeekDescribeScheduledAuditResponse(str, Enum):
    """The day of the week on which the scheduled audit takes place, either one of <code>SUN</code>, <code>MON</code>,
    <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekDescribeScheduledAuditResponseOrStr: TypeAlias = Annotated[
    DayOfWeekDescribeScheduledAuditResponse | str, open_enum_validator(DayOfWeekDescribeScheduledAuditResponse)
]
