from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_task_metadata import AuditTaskMetadata, AuditTaskMetadataDict


class ListAuditTasksResponse(SdkBaseModel):
    tasks: Optional[list[AuditTaskMetadata]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAuditTasksResponseDict(TypedDict):
    tasks: NotRequired[list[AuditTaskMetadataDict]]
    next_token: NotRequired[str]
