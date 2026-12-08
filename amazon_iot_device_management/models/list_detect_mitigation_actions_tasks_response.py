from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detect_mitigation_actions_task_summary import (
    DetectMitigationActionsTaskSummary,
    DetectMitigationActionsTaskSummaryDict,
)


class ListDetectMitigationActionsTasksResponse(SdkBaseModel):
    tasks: Optional[list[DetectMitigationActionsTaskSummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListDetectMitigationActionsTasksResponseDict(TypedDict):
    tasks: NotRequired[list[DetectMitigationActionsTaskSummaryDict]]
    next_token: NotRequired[str]
