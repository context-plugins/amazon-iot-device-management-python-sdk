from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .abort_config_job import AbortConfigJob, AbortConfigJobDict
from .document_parameters import DocumentParameters, DocumentParametersDict
from .enums.job_status_job import JobStatusJobOrStr
from .enums.target_selection_job import TargetSelectionJobOrStr
from .job_executions_retry_config_job import JobExecutionsRetryConfigJob, JobExecutionsRetryConfigJobDict
from .job_executions_rollout_config_job import JobExecutionsRolloutConfigJob, JobExecutionsRolloutConfigJobDict
from .job_process_details_job import JobProcessDetailsJob, JobProcessDetailsJobDict
from .presigned_url_config_job import PresignedUrlConfigJob, PresignedUrlConfigJobDict
from .scheduled_job_rollout import ScheduledJobRollout, ScheduledJobRolloutDict
from .scheduling_config_job import SchedulingConfigJob, SchedulingConfigJobDict
from .timeout_config_job import TimeoutConfigJob, TimeoutConfigJobDict


class Job(SdkBaseModel):
    """The <code>Job</code> object contains details about a job."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    target_selection: Optional[TargetSelectionJobOrStr] = Field(default=UNSET, alias="targetSelection")
    status: Optional[JobStatusJobOrStr] = UNSET
    force_canceled: Optional[bool] = Field(default=UNSET, alias="forceCanceled")
    reason_code: Optional[str] = Field(default=UNSET, alias="reasonCode")
    comment: Optional[str] = UNSET
    targets: Optional[list[str]] = UNSET
    description: Optional[str] = UNSET
    presigned_url_config: Optional[PresignedUrlConfigJob] = Field(default=UNSET, alias="presignedUrlConfig")
    job_executions_rollout_config: Optional[JobExecutionsRolloutConfigJob] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[AbortConfigJob] = Field(default=UNSET, alias="abortConfig")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    job_process_details: Optional[JobProcessDetailsJob] = Field(default=UNSET, alias="jobProcessDetails")
    timeout_config: Optional[TimeoutConfigJob] = Field(default=UNSET, alias="timeoutConfig")
    namespace_id: Optional[str] = Field(default=UNSET, alias="namespaceId")
    job_template_arn: Optional[str] = Field(default=UNSET, alias="jobTemplateArn")
    job_executions_retry_config: Optional[JobExecutionsRetryConfigJob] = Field(
        default=UNSET, alias="jobExecutionsRetryConfig"
    )
    document_parameters: Optional[DocumentParameters] = Field(default=UNSET, alias="documentParameters")
    is_concurrent: Optional[bool] = Field(default=UNSET, alias="isConcurrent")
    scheduling_config: Optional[SchedulingConfigJob] = Field(default=UNSET, alias="schedulingConfig")
    scheduled_job_rollouts: Optional[list[ScheduledJobRollout]] = Field(default=UNSET, alias="scheduledJobRollouts")


class JobDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    target_selection: NotRequired[TargetSelectionJobOrStr]
    status: NotRequired[JobStatusJobOrStr]
    force_canceled: NotRequired[bool]
    reason_code: NotRequired[str]
    comment: NotRequired[str]
    targets: NotRequired[list[str]]
    description: NotRequired[str]
    presigned_url_config: NotRequired[PresignedUrlConfigJobDict]
    job_executions_rollout_config: NotRequired[JobExecutionsRolloutConfigJobDict]
    abort_config: NotRequired[AbortConfigJobDict]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    job_process_details: NotRequired[JobProcessDetailsJobDict]
    timeout_config: NotRequired[TimeoutConfigJobDict]
    namespace_id: NotRequired[str]
    job_template_arn: NotRequired[str]
    job_executions_retry_config: NotRequired[JobExecutionsRetryConfigJobDict]
    document_parameters: NotRequired[DocumentParametersDict]
    is_concurrent: NotRequired[bool]
    scheduling_config: NotRequired[SchedulingConfigJobDict]
    scheduled_job_rollouts: NotRequired[list[ScheduledJobRolloutDict]]
