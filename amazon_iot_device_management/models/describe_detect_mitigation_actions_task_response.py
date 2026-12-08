from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_summary import TaskSummary, TaskSummaryDict


class DescribeDetectMitigationActionsTaskResponse(SdkBaseModel):
    task_summary: Optional[TaskSummary] = Field(default=UNSET, alias="taskSummary")


class DescribeDetectMitigationActionsTaskResponseDict(TypedDict):
    task_summary: NotRequired[TaskSummaryDict]
