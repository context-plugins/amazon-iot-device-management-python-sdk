from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.audit_task_status_audit_task_metadata import AuditTaskStatusAuditTaskMetadataOrStr
from .enums.audit_task_type_audit_task_metadata import AuditTaskTypeAuditTaskMetadataOrStr


class AuditTaskMetadata(SdkBaseModel):
    """The audits that were performed."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    task_status: Optional[AuditTaskStatusAuditTaskMetadataOrStr] = Field(default=UNSET, alias="taskStatus")
    task_type: Optional[AuditTaskTypeAuditTaskMetadataOrStr] = Field(default=UNSET, alias="taskType")


class AuditTaskMetadataDict(TypedDict):
    task_id: NotRequired[str]
    task_status: NotRequired[AuditTaskStatusAuditTaskMetadataOrStr]
    task_type: NotRequired[AuditTaskTypeAuditTaskMetadataOrStr]
