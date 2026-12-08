from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary_job_execution_summary_for_thing import (
    JobExecutionSummaryJobExecutionSummaryForThing,
    JobExecutionSummaryJobExecutionSummaryForThingDict,
)


class JobExecutionSummaryForThing(SdkBaseModel):
    """The job execution summary for a thing."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    job_execution_summary: Optional[JobExecutionSummaryJobExecutionSummaryForThing] = Field(
        default=UNSET, alias="jobExecutionSummary"
    )


class JobExecutionSummaryForThingDict(TypedDict):
    job_id: NotRequired[str]
    job_execution_summary: NotRequired[JobExecutionSummaryJobExecutionSummaryForThingDict]
