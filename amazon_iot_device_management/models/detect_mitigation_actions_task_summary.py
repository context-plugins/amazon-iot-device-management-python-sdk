from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.detect_mitigation_actions_task_status_variant_bdmute import (
    DetectMitigationActionsTaskStatusVariantBdmuteOrStr,
)
from .mitigation_action import MitigationAction, MitigationActionDict
from .target_aws_io_t_detect_api import TargetAwsIoTDetectApi, TargetAwsIoTDetectApiDict
from .task_statistics_aws_io_t_detect_api import TaskStatisticsAwsIoTDetectApi, TaskStatisticsAwsIoTDetectApiDict
from .violation_event_occurrence_range_variant_bzxlqd import (
    ViolationEventOccurrenceRangeVariantBzxlqd,
    ViolationEventOccurrenceRangeVariantBzxlqdDict,
)


class DetectMitigationActionsTaskSummary(SdkBaseModel):
    """The summary of the mitigation action tasks."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    task_status: Optional[DetectMitigationActionsTaskStatusVariantBdmuteOrStr] = Field(
        default=UNSET, alias="taskStatus"
    )
    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    task_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskEndTime")
    target: Optional[TargetAwsIoTDetectApi] = UNSET
    violation_event_occurrence_range: Optional[ViolationEventOccurrenceRangeVariantBzxlqd] = Field(
        default=UNSET, alias="violationEventOccurrenceRange"
    )
    only_active_violations_included: Optional[bool] = Field(default=UNSET, alias="onlyActiveViolationsIncluded")
    suppressed_alerts_included: Optional[bool] = Field(default=UNSET, alias="suppressedAlertsIncluded")
    actions_definition: Optional[list[MitigationAction]] = Field(default=UNSET, alias="actionsDefinition")
    task_statistics: Optional[TaskStatisticsAwsIoTDetectApi] = Field(default=UNSET, alias="taskStatistics")


class DetectMitigationActionsTaskSummaryDict(TypedDict):
    task_id: NotRequired[str]
    task_status: NotRequired[DetectMitigationActionsTaskStatusVariantBdmuteOrStr]
    task_start_time: NotRequired[RFC3339DateTime]
    task_end_time: NotRequired[RFC3339DateTime]
    target: NotRequired[TargetAwsIoTDetectApiDict]
    violation_event_occurrence_range: NotRequired[ViolationEventOccurrenceRangeVariantBzxlqdDict]
    only_active_violations_included: NotRequired[bool]
    suppressed_alerts_included: NotRequired[bool]
    actions_definition: NotRequired[list[MitigationActionDict]]
    task_statistics: NotRequired[TaskStatisticsAwsIoTDetectApiDict]
