from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_execution_status_variant_pxadki import JobExecutionStatusVariantPxadkiOrStr
from .status_details import StatusDetails, StatusDetailsDict


class JobExecution(SdkBaseModel):
    """The job execution object represents the execution of a job on a particular device."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    status: Optional[JobExecutionStatusVariantPxadkiOrStr] = UNSET
    force_canceled: Optional[bool] = Field(default=UNSET, alias="forceCanceled")
    status_details: Optional[StatusDetails] = Field(default=UNSET, alias="statusDetails")
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    queued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="queuedAt")
    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    version_number: Optional[int] = Field(default=UNSET, alias="versionNumber")
    approximate_seconds_before_timed_out: Optional[int] = Field(default=UNSET, alias="approximateSecondsBeforeTimedOut")


class JobExecutionDict(TypedDict):
    job_id: NotRequired[str]
    status: NotRequired[JobExecutionStatusVariantPxadkiOrStr]
    force_canceled: NotRequired[bool]
    status_details: NotRequired[StatusDetailsDict]
    thing_arn: NotRequired[str]
    queued_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    execution_number: NotRequired[int]
    version_number: NotRequired[int]
    approximate_seconds_before_timed_out: NotRequired[int]
