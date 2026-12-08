from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .abort_config import AbortConfig, AbortConfigDict
from .job_executions_retry_config_describe_job_template_response import (
    JobExecutionsRetryConfigDescribeJobTemplateResponse,
    JobExecutionsRetryConfigDescribeJobTemplateResponseDict,
)
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class DescribeJobTemplateResponse(SdkBaseModel):
    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    job_template_id: Optional[str] = Field(default=UNSET, alias="jobTemplateId")
    description: Optional[str] = UNSET
    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    document: Optional[str] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    """Configuration for pre-signed S3 URLs."""

    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    """Allows you to create a staged rollout of a job."""

    abort_config: Optional[AbortConfig] = Field(default=UNSET, alias="abortConfig")
    """The criteria that determine when and how a job abort takes place."""

    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    """Specifies the amount of time each device has to finish its execution of the job. A timer is started when the job
    execution status is set to <code>IN_PROGRESS</code>. If the job execution status is not set to another terminal
    state before the timer expires, it will be automatically set to <code>TIMED_OUT</code>."""

    job_executions_retry_config: Optional[JobExecutionsRetryConfigDescribeJobTemplateResponse] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")


class DescribeJobTemplateResponseDict(TypedDict):
    job_template_arn: NotRequired[str]
    job_template_id: NotRequired[str]
    description: NotRequired[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigDescribeJobTemplateResponseDict]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
