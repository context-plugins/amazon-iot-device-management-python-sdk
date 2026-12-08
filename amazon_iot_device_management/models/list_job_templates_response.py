from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_template_summary import JobTemplateSummary, JobTemplateSummaryDict


class ListJobTemplatesResponse(SdkBaseModel):
    job_templates: Optional[list[JobTemplateSummary]] = Field(default=UNSET, alias="jobTemplates")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListJobTemplatesResponseDict(TypedDict):
    job_templates: NotRequired[list[JobTemplateSummaryDict]]
    next_token: NotRequired[str]
