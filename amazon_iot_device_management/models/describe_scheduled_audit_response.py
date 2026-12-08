from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.audit_frequency_describe_scheduled_audit_response import AuditFrequencyDescribeScheduledAuditResponseOrStr
from .enums.day_of_week_describe_scheduled_audit_response import DayOfWeekDescribeScheduledAuditResponseOrStr


class DescribeScheduledAuditResponse(SdkBaseModel):
    frequency: Optional[AuditFrequencyDescribeScheduledAuditResponseOrStr] = UNSET
    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    day_of_week: Optional[DayOfWeekDescribeScheduledAuditResponseOrStr] = Field(default=UNSET, alias="dayOfWeek")
    target_check_names: Optional[list[str]] = Field(default=UNSET, alias="targetCheckNames")
    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    scheduled_audit_arn: Optional[str] = Field(default=UNSET, alias="scheduledAuditArn")


class DescribeScheduledAuditResponseDict(TypedDict):
    frequency: NotRequired[AuditFrequencyDescribeScheduledAuditResponseOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekDescribeScheduledAuditResponseOrStr]
    target_check_names: NotRequired[list[str]]
    scheduled_audit_name: NotRequired[str]
    scheduled_audit_arn: NotRequired[str]
