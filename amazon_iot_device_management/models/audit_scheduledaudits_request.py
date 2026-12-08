from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week_audit_scheduledaudits_request import DayOfWeekAuditScheduledauditsRequestOrStr
from .enums.frequency import FrequencyOrStr
from .tag_model import TagModel, TagModelDict


class AuditScheduledauditsRequest(SdkBaseModel):
    frequency: FrequencyOrStr
    """How often the scheduled audit takes place, either <code>DAILY</code>, <code>WEEKLY</code>, <code>BIWEEKLY</code>
    or <code>MONTHLY</code>. The start time of each audit is determined by the system."""

    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    """The day of the month on which the scheduled audit takes place. This can be "1" through "31" or "LAST". This field
    is required if the "frequency" parameter is set to <code>MONTHLY</code>. If days 29 to 31 are specified, and the
    month doesn't have that many days, the audit takes place on the <code>LAST</code> day of the month."""

    day_of_week: Optional[DayOfWeekAuditScheduledauditsRequestOrStr] = Field(default=UNSET, alias="dayOfWeek")
    """The day of the week on which the scheduled audit takes place, either <code>SUN</code>, <code>MON</code>,
    <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>. This field is required
    if the <code>frequency</code> parameter is set to <code>WEEKLY</code> or <code>BIWEEKLY</code>."""

    target_check_names: list[str] = Field(alias="targetCheckNames")
    """Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use
    <code>DescribeAccountAuditConfiguration</code> to see the list of all checks, including those that are enabled or
    use <code>UpdateAccountAuditConfiguration</code> to select which checks are enabled.)"""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the scheduled audit."""


class AuditScheduledauditsRequestDict(TypedDict):
    frequency: FrequencyOrStr
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekAuditScheduledauditsRequestOrStr]
    target_check_names: list[str]
    tags: NotRequired[list[TagModelDict]]
