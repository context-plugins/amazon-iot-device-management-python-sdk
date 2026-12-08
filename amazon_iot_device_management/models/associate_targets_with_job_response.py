from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateTargetsWithJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    description: Optional[str] = UNSET


class AssociateTargetsWithJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    description: NotRequired[str]
