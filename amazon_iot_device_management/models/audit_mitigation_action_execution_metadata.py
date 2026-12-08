from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.audit_mitigation_actions_execution_status_audit_mitigation_action_execution_metadata import (
    AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadataOrStr,
)


class AuditMitigationActionExecutionMetadata(SdkBaseModel):
    """Returned by ListAuditMitigationActionsTask, this object contains information that describes a mitigation action
    that has been started."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    finding_id: Optional[str] = Field(default=UNSET, alias="findingId")
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    status: Optional[AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadataOrStr] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    message: Optional[str] = UNSET


class AuditMitigationActionExecutionMetadataDict(TypedDict):
    task_id: NotRequired[str]
    finding_id: NotRequired[str]
    action_name: NotRequired[str]
    action_id: NotRequired[str]
    status: NotRequired[AuditMitigationActionsExecutionStatusAuditMitigationActionExecutionMetadataOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    error_code: NotRequired[str]
    message: NotRequired[str]
