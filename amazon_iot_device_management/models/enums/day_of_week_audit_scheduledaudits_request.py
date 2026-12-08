from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeekAuditScheduledauditsRequest(str, Enum):
    """The day of the week on which the scheduled audit takes place, either <code>SUN</code>, <code>MON</code>,
    <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>. This field is required
    if the <code>frequency</code> parameter is set to <code>WEEKLY</code> or <code>BIWEEKLY</code>."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekAuditScheduledauditsRequestOrStr: TypeAlias = Annotated[
    DayOfWeekAuditScheduledauditsRequest | str, open_enum_validator(DayOfWeekAuditScheduledauditsRequest)
]
