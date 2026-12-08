from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary_job_execution_summary_for_job import (
    JobExecutionSummaryJobExecutionSummaryForJob,
    JobExecutionSummaryJobExecutionSummaryForJobDict,
)


class JobExecutionSummaryForJob(SdkBaseModel):
    """Contains a summary of information about job executions for a specific job."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    job_execution_summary: Optional[JobExecutionSummaryJobExecutionSummaryForJob] = Field(
        default=UNSET, alias="jobExecutionSummary"
    )


class JobExecutionSummaryForJobDict(TypedDict):
    thing_arn: NotRequired[str]
    job_execution_summary: NotRequired[JobExecutionSummaryJobExecutionSummaryForJobDict]
