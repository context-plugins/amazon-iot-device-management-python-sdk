from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .audit_check_to_actions_mapping import AuditCheckToActionsMapping, AuditCheckToActionsMappingDict
from .enums.audit_mitigation_actions_task_status_describe_audit_mitigation_actions_task_response import (
    AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponseOrStr,
)
from .mitigation_action import MitigationAction, MitigationActionDict
from .target import Target, TargetDict
from .task_statistics_describe_audit_mitigation_actions_task_response import (
    TaskStatisticsDescribeAuditMitigationActionsTaskResponse,
    TaskStatisticsDescribeAuditMitigationActionsTaskResponseDict,
)


class DescribeAuditMitigationActionsTaskResponse(SdkBaseModel):
    task_status: Optional[AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponseOrStr] = Field(
        default=UNSET, alias="taskStatus"
    )
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    task_statistics: Optional[TaskStatisticsDescribeAuditMitigationActionsTaskResponse] = Field(
        default=UNSET, alias="taskStatistics"
    )
    target: Optional[Target] = UNSET
    audit_check_to_actions_mapping: Optional[AuditCheckToActionsMapping] = Field(
        default=UNSET, alias="auditCheckToActionsMapping"
    )
    actions_definition: Optional[list[MitigationAction]] = Field(default=UNSET, alias="actionsDefinition")


class DescribeAuditMitigationActionsTaskResponseDict(TypedDict):
    task_status: NotRequired[AuditMitigationActionsTaskStatusDescribeAuditMitigationActionsTaskResponseOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    task_statistics: NotRequired[TaskStatisticsDescribeAuditMitigationActionsTaskResponseDict]
    target: NotRequired[TargetDict]
    audit_check_to_actions_mapping: NotRequired[AuditCheckToActionsMappingDict]
    actions_definition: NotRequired[list[MitigationActionDict]]
