from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.audit_mitigation_actions_task_status_audit_mitigation_actions_task_metadata import (
    AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadataOrStr,
)


class AuditMitigationActionsTaskMetadata(SdkBaseModel):
    """Information about an audit mitigation actions task that is returned by
    <code>ListAuditMitigationActionsTasks</code>."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    task_status: Optional[AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadataOrStr] = Field(
        default=UNSET, alias="taskStatus"
    )


class AuditMitigationActionsTaskMetadataDict(TypedDict):
    task_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    task_status: NotRequired[AuditMitigationActionsTaskStatusAuditMitigationActionsTaskMetadataOrStr]
