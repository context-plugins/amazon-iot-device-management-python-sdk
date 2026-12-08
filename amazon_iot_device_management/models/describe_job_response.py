from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_describe_job_response import JobDescribeJobResponse, JobDescribeJobResponseDict


class DescribeJobResponse(SdkBaseModel):
    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    job: Optional[JobDescribeJobResponse] = UNSET


class DescribeJobResponseDict(TypedDict):
    document_source: NotRequired[str]
    job: NotRequired[JobDescribeJobResponseDict]
