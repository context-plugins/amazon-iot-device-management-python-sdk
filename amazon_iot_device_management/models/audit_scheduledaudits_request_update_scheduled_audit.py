from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week_audit_scheduledaudits_request_update_scheduled_audit import (
    DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr,
)
from .enums.frequency_audit_scheduledaudits_request import FrequencyAuditScheduledauditsRequestOrStr


class AuditScheduledauditsRequestUpdateScheduledAudit(SdkBaseModel):
    frequency: Optional[FrequencyAuditScheduledauditsRequestOrStr] = UNSET
    """How often the scheduled audit takes place, either <code>DAILY</code>, <code>WEEKLY</code>, <code>BIWEEKLY</code>,
    or <code>MONTHLY</code>. The start time of each audit is determined by the system."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit takes place. This can be <code>1</code> through <code>31</code>
    or <code>LAST</code>. This field is required if the <code>frequency</code> parameter is set to <code>MONTHLY</code>.
    If days 29-31 are specified, and the month does not have that many days, the audit takes place on the "LAST" day of
    the month."""

    day_of_week: Optional[DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr] = Field(
        default=UNSET, alias="dayOfWeek"
    )
    """The day of the week on which the scheduled audit takes place. This can be one of <code>SUN</code>,
    <code>MON</code>, <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>. This
    field is required if the "frequency" parameter is set to <code>WEEKLY</code> or <code>BIWEEKLY</code>."""

    target_check_names: Optional[list[str]] = Field(default=UNSET, alias="targetCheckNames")
    """Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use
    <code>DescribeAccountAuditConfiguration</code> to see the list of all checks, including those that are enabled or
    use <code>UpdateAccountAuditConfiguration</code> to select which checks are enabled.)"""


class AuditScheduledauditsRequestUpdateScheduledAuditDict(TypedDict):
    frequency: NotRequired[FrequencyAuditScheduledauditsRequestOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekAuditScheduledauditsRequestUpdateScheduledAuditOrStr]
    target_check_names: NotRequired[list[str]]
