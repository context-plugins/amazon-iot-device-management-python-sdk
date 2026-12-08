from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class ListJobsResponse(SdkBaseModel):
    jobs: Optional[list[JobSummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListJobsResponseDict(TypedDict):
    jobs: NotRequired[list[JobSummaryDict]]
    next_token: NotRequired[str]
