from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary_for_thing import JobExecutionSummaryForThing, JobExecutionSummaryForThingDict


class ListJobExecutionsForThingResponse(SdkBaseModel):
    execution_summaries: Optional[list[JobExecutionSummaryForThing]] = Field(default=UNSET, alias="executionSummaries")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListJobExecutionsForThingResponseDict(TypedDict):
    execution_summaries: NotRequired[list[JobExecutionSummaryForThingDict]]
    next_token: NotRequired[str]
