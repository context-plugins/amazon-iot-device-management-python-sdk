from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .audit_details import AuditDetails, AuditDetailsDict
from .enums.audit_task_status_describe_audit_task_response import AuditTaskStatusDescribeAuditTaskResponseOrStr
from .enums.audit_task_type_describe_audit_task_response import AuditTaskTypeDescribeAuditTaskResponseOrStr
from .task_statistics_describe_audit_task_response import (
    TaskStatisticsDescribeAuditTaskResponse,
    TaskStatisticsDescribeAuditTaskResponseDict,
)


class DescribeAuditTaskResponse(SdkBaseModel):
    task_status: Optional[AuditTaskStatusDescribeAuditTaskResponseOrStr] = Field(default=UNSET, alias="taskStatus")
    task_type: Optional[AuditTaskTypeDescribeAuditTaskResponseOrStr] = Field(default=UNSET, alias="taskType")
    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    task_statistics: Optional[TaskStatisticsDescribeAuditTaskResponse] = Field(default=UNSET, alias="taskStatistics")
    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    audit_details: Optional[AuditDetails] = Field(default=UNSET, alias="auditDetails")


class DescribeAuditTaskResponseDict(TypedDict):
    task_status: NotRequired[AuditTaskStatusDescribeAuditTaskResponseOrStr]
    task_type: NotRequired[AuditTaskTypeDescribeAuditTaskResponseOrStr]
    task_start_time: NotRequired[RFC3339DateTime]
    task_statistics: NotRequired[TaskStatisticsDescribeAuditTaskResponseDict]
    scheduled_audit_name: NotRequired[str]
    audit_details: NotRequired[AuditDetailsDict]
