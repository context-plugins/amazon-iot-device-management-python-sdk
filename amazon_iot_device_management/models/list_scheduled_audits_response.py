from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_audit_metadata import ScheduledAuditMetadata, ScheduledAuditMetadataDict


class ListScheduledAuditsResponse(SdkBaseModel):
    scheduled_audits: Optional[list[ScheduledAuditMetadata]] = Field(default=UNSET, alias="scheduledAudits")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListScheduledAuditsResponseDict(TypedDict):
    scheduled_audits: NotRequired[list[ScheduledAuditMetadataDict]]
    next_token: NotRequired[str]
