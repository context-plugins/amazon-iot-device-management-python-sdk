from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeekAuditScheduledauditsRequestUpdateScheduledAudit(str, Enum):
    """The day of the week on which the scheduled audit takes place. This can be one of <code>SUN</code>,
    <code>MON</code>, <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>. This
    field is required if the "frequency" parameter is set to <code>WEEKLY</code> or <code>BIWEEKLY</code>."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr: TypeAlias = Annotated[
    DayOfWeekAuditScheduledauditsRequestUpdateScheduledAudit | str,
    open_enum_validator(DayOfWeekAuditScheduledauditsRequestUpdateScheduledAudit),
]
