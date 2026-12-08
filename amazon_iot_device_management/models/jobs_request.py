from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_config_jobs_request import AbortConfigJobsRequest, AbortConfigJobsRequestDict
from .enums.target_selection_variant_wqgwha import TargetSelectionVariantWqgwhaOrStr
from .job_executions_retry_config_jobs_request import (
    JobExecutionsRetryConfigJobsRequest,
    JobExecutionsRetryConfigJobsRequestDict,
)
from .job_executions_rollout_config import JobExecutionsRolloutConfig, JobExecutionsRolloutConfigDict
from .presigned_url_config import PresignedUrlConfig, PresignedUrlConfigDict
from .scheduling_config import SchedulingConfig, SchedulingConfigDict
from .tag_model import TagModel, TagModelDict
from .timeout_config import TimeoutConfig, TimeoutConfigDict


class JobsRequest(SdkBaseModel):
    targets: list[str]
    """A list of things and thing groups to which the job should be sent."""

    document_source: Optional[str] = Field(default=UNSET, alias="documentSource")
    """<p>An S3 link to the job document. Required if you don't specify a value for <code>document</code>.</p> <note>
    <p>If the job document resides in an S3 bucket, you must use a placeholder link when specifying the document.</p>
    <p>The placeholder link is of the following form:</p> <p>
    <code>${aws:iot:s3-presigned-url:https://s3.amazonaws.com/<i>bucket</i>/<i>key</i>}</code> </p> <p>where
    <i>bucket</i> is your bucket name and <i>key</i> is the object in the bucket to which you are linking.</p>
    </note>"""

    document: Optional[str] = UNSET
    """The job document. Required if you don't specify a value for <code>documentSource</code>."""

    description: Optional[str] = UNSET
    """A short text description of the job."""

    presigned_url_config: Optional[PresignedUrlConfig] = Field(default=UNSET, alias="presignedUrlConfig")
    """Configuration for pre-signed S3 URLs."""

    target_selection: Optional[TargetSelectionVariantWqgwhaOrStr] = Field(default=UNSET, alias="targetSelection")
    """<p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things
    specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a
    change is detected in a target. For example, a job will run on a thing when the thing is added to a target group,
    even after the job was completed by all things originally in the group.</p> <note> <p>We recommend that you use
    continuous jobs instead of snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that
    join the group receive the job execution even after the job has been created.</p> </note>"""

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

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the job."""

    namespace_id: Optional[str] = Field(default=UNSET, alias="namespaceId")
    """<p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this
    parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the
    following format.</p> <p>
    <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note>
    <p>The <code>namespaceId</code> feature is in public preview.</p> </note>"""

    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    """The ARN of the job template used to create the job."""

    job_executions_retry_config: Optional[JobExecutionsRetryConfigJobsRequest] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    """The configuration that determines how many retries are allowed for each failure type for a job."""

    document_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="documentParameters")
    """<p>Parameters of an Amazon Web Services managed template that you can specify to create the job document.</p>
    <note> <p> <code>documentParameters</code> can only be used when creating jobs from Amazon Web Services managed
    templates. This parameter can't be used with custom job templates or to create jobs from them.</p> </note>"""

    scheduling_config: Optional[SchedulingConfig] = Field(default=UNSET, alias="schedulingConfig")
    """Specifies the date and time that a job will begin the rollout of the job document to all devices in the target
    group. Additionally, you can specify the end behavior for each job execution when it reaches the scheduled end
    time."""


class JobsRequestDict(TypedDict):
    targets: list[str]
    document_source: NotRequired[str]
    document: NotRequired[str]
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigDict]
    target_selection: NotRequired[TargetSelectionVariantWqgwhaOrStr]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigDict]
    abort_config: NotRequired[AbortConfigJobsRequestDict]
    timeout_config: NotRequired[TimeoutConfigDict]
    tags: NotRequired[list[TagModelDict]]
    namespace_id: NotRequired[str]
    job_template_arn: NotRequired[str]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigJobsRequestDict]
    document_parameters: NotRequired[dict[str, str]]
    scheduling_config: NotRequired[SchedulingConfigDict]
