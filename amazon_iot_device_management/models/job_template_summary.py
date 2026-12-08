from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class JobTemplateSummary(SdkBaseModel):
    """An object that contains information about the job template."""

    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    description: Optional[str] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")


class JobTemplateSummaryDict(TypedDict):
    job_template_arn: NotRequired[str]
    job_template_id: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
