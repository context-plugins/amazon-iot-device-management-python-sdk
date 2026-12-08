from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config_jobs_request import AbortConfigJobsRequest, AbortConfigJobsRequestDict
from .job_executions_retry_config_jobs_request import (
    JobExecutionsRetryConfigJobsRequest,
    JobExecutionsRetryConfigJobsRequestDict,
)
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobsRequestUpdateJob(SdkBaseModel):
    description: Optional[str] = UNSET
    """A short text description of the job."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    """Configuration for pre-signed S3 URLs."""

    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    """Allows you to create a staged rollout of a job."""

    abort_config: Optional[AbortConfigJobsRequest] = Field(default=UNSET, alias="abortConfig")
    """The criteria that determine when and how a job abort takes place."""

    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    """Specifies the amount of time each device has to finish its execution of the job. A timer is started when the job
    execution status is set to <code>IN_PROGRESS</code>. If the job execution status is not set to another terminal
    state before the timer expires, it will be automatically set to <code>TIMED_OUT</code>."""

    job_executions_retry_config: Optional[JobExecutionsRetryConfigJobsRequest] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    """The configuration that determines how many retries are allowed for each failure type for a job."""


class JobsRequestUpdateJobDict(TypedDict):
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigJobsRequestDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigJobsRequestDict]
