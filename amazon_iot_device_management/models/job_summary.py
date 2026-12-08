from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status_job_summary import JobStatusJobSummaryOrStr
from .enums.target_selection_variant_wqgwha import TargetSelectionVariantWqgwhaOrStr


class JobSummary(SdkBaseModel):
    """The job summary."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    target_selection: Optional[TargetSelectionVariantWqgwhaOrStr] = Field(default=UNSET, alias="targetSelection")
    status: Optional[JobStatusJobSummaryOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    is_concurrent: Optional[bool] = Field(default=UNSET, alias="isConcurrent")


class JobSummaryDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    thing_group_id: NotRequired[str]
    target_selection: NotRequired[TargetSelectionVariantWqgwhaOrStr]
    status: NotRequired[JobStatusJobSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    is_concurrent: NotRequired[bool]
