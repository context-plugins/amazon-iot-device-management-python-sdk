from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.audit_frequency_scheduled_audit_metadata import AuditFrequencyScheduledAuditMetadataOrStr
from .enums.day_of_week_scheduled_audit_metadata import DayOfWeekScheduledAuditMetadataOrStr


class ScheduledAuditMetadata(SdkBaseModel):
    """Information about the scheduled audit."""

    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    scheduled_audit_arn: Optional[str] = Field(default=UNSET, alias="scheduledAuditArn")
    frequency: Optional[AuditFrequencyScheduledAuditMetadataOrStr] = UNSET
    day_of_month: Optional[str] = Field(default=UNSET, alias="dayOfMonth")
    day_of_week: Optional[DayOfWeekScheduledAuditMetadataOrStr] = Field(default=UNSET, alias="dayOfWeek")


class ScheduledAuditMetadataDict(TypedDict):
    scheduled_audit_name: NotRequired[str]
    scheduled_audit_arn: NotRequired[str]
    frequency: NotRequired[AuditFrequencyScheduledAuditMetadataOrStr]
    day_of_month: NotRequired[str]
    day_of_week: NotRequired[DayOfWeekScheduledAuditMetadataOrStr]
