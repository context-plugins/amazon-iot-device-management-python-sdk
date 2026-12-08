from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.detect_mitigation_action_execution_status_detect_mitigation_action_execution import (
    DetectMitigationActionExecutionStatusDetectMitigationActionExecutionOrStr,
)


class DetectMitigationActionExecution(SdkBaseModel):
    """Describes which mitigation actions should be executed."""

    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    execution_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionStartDate")
    execution_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionEndDate")
    status: Optional[DetectMitigationActionExecutionStatusDetectMitigationActionExecutionOrStr] = UNSET
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    message: Optional[str] = UNSET


class DetectMitigationActionExecutionDict(TypedDict):
    task_id: NotRequired[str]
    violation_id: NotRequired[str]
    action_name: NotRequired[str]
    thing_name: NotRequired[str]
    execution_start_date: NotRequired[RFC3339DateTime]
    execution_end_date: NotRequired[RFC3339DateTime]
    status: NotRequired[DetectMitigationActionExecutionStatusDetectMitigationActionExecutionOrStr]
    error_code: NotRequired[str]
    message: NotRequired[str]
