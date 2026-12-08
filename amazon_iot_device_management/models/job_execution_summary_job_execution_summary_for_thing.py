from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_execution_status_job_execution_summary import JobExecutionStatusJobExecutionSummaryOrStr


class JobExecutionSummaryJobExecutionSummaryForThing(SdkBaseModel):
    status: Optional[JobExecutionStatusJobExecutionSummaryOrStr] = UNSET
    queued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="queuedAt")
    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    retry_attempt: Optional[int] = Field(default=UNSET, alias="retryAttempt")


class JobExecutionSummaryJobExecutionSummaryForThingDict(TypedDict):
    status: NotRequired[JobExecutionStatusJobExecutionSummaryOrStr]
    queued_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    execution_number: NotRequired[int]
    retry_attempt: NotRequired[int]
