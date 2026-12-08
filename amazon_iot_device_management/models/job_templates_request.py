from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config_job_templates_request import AbortConfigJobTemplatesRequest, AbortConfigJobTemplatesRequestDict
from .job_executions_retry_config_job_templates_request import (
    JobExecutionsRetryConfigJobTemplatesRequest,
    JobExecutionsRetryConfigJobTemplatesRequestDict,
)
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .tag_model import TagModel, TagModelDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobTemplatesRequest(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The ARN of the job to use as the basis for the job template."""

    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """<p>An S3 link to the job document to use in the template. Required if you don't specify a value for
    <code>document</code>.</p> <note> <p>If the job document resides in an S3 bucket, you must use a placeholder link
    when specifying the document.</p> <p>The placeholder link is of the following form:</p> <p>
    <code>${aws:iot:s3-presigned-url:https://s3.amazonaws.com/<i>bucket</i>/<i>key</i>}</code> </p> <p>where
    <i>bucket</i> is your bucket name and <i>key</i> is the object in the bucket to which you are linking.</p>
    </note>"""

    document: Optional[str] = UNSET
    """The job document. Required if you don't specify a value for <code>documentSource</code>."""

    description: str
    """A description of the job document."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    """Configuration for pre-signed S3 URLs."""

    job_executions_rollout_config: Optional[JobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    """Allows you to create a staged rollout of a job."""

    abort_config: Optional[AbortConfigJobTemplatesRequest] = Field(default=UNSET, alias="abortConfig")
    """The criteria that determine when and how a job abort takes place."""

    timeout_config: Optional[TimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    """Specifies the amount of time each device has to finish its execution of the job. A timer is started when the job
    execution status is set to <code>IN_PROGRESS</code>. If the job execution status is not set to another terminal
    state before the timer expires, it will be automatically set to <code>TIMED_OUT</code>."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the job template."""

    job_executions_retry_config: Optional[JobExecutionsRetryConfigJobTemplatesRequest] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    """The configuration that determines how many retries are allowed for each failure type for a job."""

    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")
    """Allows you to configure an optional maintenance window for the rollout of a job document to all devices in the
    target group for a job."""


class JobTemplatesRequestDict(TypedDict):
    job_arn: NotRequired[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    description: str
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigJobTemplatesRequestDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    tags: NotRequired[list[TagModelDict]]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigJobTemplatesRequestDict]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
