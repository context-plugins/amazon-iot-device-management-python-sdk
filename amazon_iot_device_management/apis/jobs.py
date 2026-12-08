from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_targets_with_job_error import (
    AssociateTargetsWithJobErrorBody,
    associate_targets_with_job_error_mapper,
)
from ..errors.cancel_job_error import CancelJobErrorBody, cancel_job_error_mapper
from ..errors.create_job_error import CreateJobErrorBody, create_job_error_mapper
from ..errors.delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from ..errors.describe_job_error import DescribeJobErrorBody, describe_job_error_mapper
from ..errors.get_job_document_error import GetJobDocumentErrorBody, get_job_document_error_mapper
from ..errors.list_job_executions_for_job_error import (
    ListJobExecutionsForJobErrorBody,
    list_job_executions_for_job_error_mapper,
)
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.update_job_error import UpdateJobErrorBody, update_job_error_mapper
from ..models.associate_targets_with_job_response import AssociateTargetsWithJobResponse
from ..models.cancel_job_response import CancelJobResponse
from ..models.create_job_response import CreateJobResponse
from ..models.describe_job_response import DescribeJobResponse
from ..models.enums.job_execution_status import JobExecutionStatusOrStr
from ..models.enums.job_status import JobStatusOrStr
from ..models.enums.target_selection import TargetSelectionOrStr
from ..models.get_job_document_response import GetJobDocumentResponse
from ..models.jobs_cancel_request import JobsCancelRequest, JobsCancelRequestDict
from ..models.jobs_request import JobsRequest, JobsRequestDict
from ..models.jobs_request_update_job import JobsRequestUpdateJob, JobsRequestUpdateJobDict
from ..models.jobs_targets_request import JobsTargetsRequest, JobsTargetsRequestDict
from ..models.list_job_executions_for_job_response import ListJobExecutionsForJobResponse
from ..models.list_jobs_response import ListJobsResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def associate_targets_with_job(
        self,
        job_id: str,
        body: JobsTargetsRequest | JobsTargetsRequestDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateTargetsWithJobResponse:
        """Associates a group with a continuous job. The following criteria must be met:

        The job must have been created with the targetSelection field set to "CONTINUOUS".

        The job status must currently be "IN_PROGRESS".

        The total number of targets associated with a job must not exceed 100.

        Requires permission to access the AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException LimitExceededException ThrottlingException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.associate_targets_with_job(
                job_id,
                body,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def cancel_job(
        self,
        job_id: str,
        body: JobsCancelRequest | JobsCancelRequestDict,
        *,
        force: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """Cancels a job.

        Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            force: <p>(Optional) If <code>true</code> job executions with status "IN_PROGRESS" and "QUEUED" are
                canceled, otherwise only job executions with status "QUEUED" are canceled. The default is
                <code>false</code>.</p> <p>Canceling a job which is "IN_PROGRESS", will cause a device which is
                executing the job to be unable to update the job execution status. Use caution and ensure that each
                device executing a job which is canceled is able to recover to a valid state.</p>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                LimitExceededException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_job(
                job_id,
                body,
                force=force,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def create_job(
        self,
        job_id: str,
        body: JobsRequest | JobsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job.

        Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your Amazon Web Services account. We recommend using a
                UUID. Alpha-numeric characters, "-" and "_" are valid for use here.
            body: The request body.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ResourceAlreadyExistsException
                LimitExceededException ThrottlingException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_job(
                job_id,
                body,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a job and its related job executions.

        Deleting a job may take time, depending on the number of job executions created for the job and various other
        factors. While the job is being deleted, the status of the job will be shown as "DELETION_IN_PROGRESS".
        Attempting to delete or cancel a job whose status is already "DELETION_IN_PROGRESS" will result in an error.

        Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same time, or a LimitExceededException will occur.

        Requires permission to access the DeleteJob action.

        Args:
            job_id: <p>The ID of the job to be deleted.</p> <p>After a job deletion is completed, you may reuse this
                jobId when you create a new job. However, this is not recommended, and you must ensure that your devices
                are not using the jobId to refer to the deleted job.</p>
            force: <p>(Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete
                a job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default
                is false.</p> <note> <p>Deleting a job which is "IN_PROGRESS", will cause a device which is executing
                the job to be unable to access job information or update the job execution status. Use caution and
                ensure that each device executing a job which is deleted is able to recover to a valid state.</p>
                </note>
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException InvalidStateTransitionException ResourceNotFoundException
                LimitExceededException ThrottlingException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_job(
                job_id,
                force=force,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def describe_job(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobResponse:
        """Describes a job.

        Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_job(
                job_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def get_job_document(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetJobDocumentResponse:
        """Gets a job document.

        Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_job_document(
                job_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job.

        Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_executions_for_job(
                job_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def list_jobs(
        self,
        *,
        status: JobStatusOrStr | None = None,
        target_selection: TargetSelectionOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs.

        Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: <p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after
                all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also
                be run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. </p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic
                thing group targets. By using continuous jobs, devices that join the group receive the job execution
                even after the job has been created.</p> </note>
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_jobs(
                status=status,
                target_selection=target_selection,
                max_results=max_results,
                next_token=next_token,
                thing_group_name=thing_group_name,
                thing_group_id=thing_group_id,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    def update_job(
        self,
        job_id: str,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates supported fields of the specified job.

        Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_job(
                job_id,
                body,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def associate_targets_with_job(
        self,
        job_id: str,
        body: JobsTargetsRequest | JobsTargetsRequestDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateTargetsWithJobResponse:
        """Associates a group with a continuous job. The following criteria must be met:

        The job must have been created with the targetSelection field set to "CONTINUOUS".

        The job status must currently be "IN_PROGRESS".

        The total number of targets associated with a job must not exceed 100.

        Requires permission to access the AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException LimitExceededException ThrottlingException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_targets_with_job(
                job_id,
                body,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def cancel_job(
        self,
        job_id: str,
        body: JobsCancelRequest | JobsCancelRequestDict,
        *,
        force: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """Cancels a job.

        Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            force: <p>(Optional) If <code>true</code> job executions with status "IN_PROGRESS" and "QUEUED" are
                canceled, otherwise only job executions with status "QUEUED" are canceled. The default is
                <code>false</code>.</p> <p>Canceling a job which is "IN_PROGRESS", will cause a device which is
                executing the job to be unable to update the job execution status. Use caution and ensure that each
                device executing a job which is canceled is able to recover to a valid state.</p>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                LimitExceededException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job(
                job_id,
                body,
                force=force,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def create_job(
        self,
        job_id: str,
        body: JobsRequest | JobsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job.

        Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your Amazon Web Services account. We recommend using a
                UUID. Alpha-numeric characters, "-" and "_" are valid for use here.
            body: The request body.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ResourceAlreadyExistsException
                LimitExceededException ThrottlingException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_job(
                job_id,
                body,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a job and its related job executions.

        Deleting a job may take time, depending on the number of job executions created for the job and various other
        factors. While the job is being deleted, the status of the job will be shown as "DELETION_IN_PROGRESS".
        Attempting to delete or cancel a job whose status is already "DELETION_IN_PROGRESS" will result in an error.

        Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same time, or a LimitExceededException will occur.

        Requires permission to access the DeleteJob action.

        Args:
            job_id: <p>The ID of the job to be deleted.</p> <p>After a job deletion is completed, you may reuse this
                jobId when you create a new job. However, this is not recommended, and you must ensure that your devices
                are not using the jobId to refer to the deleted job.</p>
            force: <p>(Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete
                a job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default
                is false.</p> <note> <p>Deleting a job which is "IN_PROGRESS", will cause a device which is executing
                the job to be unable to access job information or update the job execution status. Use caution and
                ensure that each device executing a job which is deleted is able to recover to a valid state.</p>
                </note>
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException InvalidStateTransitionException ResourceNotFoundException
                LimitExceededException ThrottlingException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job(
                job_id,
                force=force,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def describe_job(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobResponse:
        """Describes a job.

        Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job(
                job_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def get_job_document(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetJobDocumentResponse:
        """Gets a job document.

        Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_job_document(
                job_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job.

        Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_executions_for_job(
                job_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def list_jobs(
        self,
        *,
        status: JobStatusOrStr | None = None,
        target_selection: TargetSelectionOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs.

        Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: <p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after
                all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also
                be run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. </p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic
                thing group targets. By using continuous jobs, devices that join the group receive the job execution
                even after the job has been created.</p> </note>
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_jobs(
                status=status,
                target_selection=target_selection,
                max_results=max_results,
                next_token=next_token,
                thing_group_name=thing_group_name,
                thing_group_id=thing_group_id,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    async def update_job(
        self,
        job_id: str,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates supported fields of the specified job.

        Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_job(
                job_id,
                body,
                namespace_id=namespace_id,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_targets_with_job(
        self,
        job_id: str,
        body: JobsTargetsRequest | JobsTargetsRequestDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]:
        """Associates a group with a continuous job. The following criteria must be met:

        The job must have been created with the targetSelection field set to "CONTINUOUS".

        The job status must currently be "IN_PROGRESS".

        The total number of targets associated with a job must not exceed 100.

        Requires permission to access the AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{jobId}/targets"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsTargetsRequest | JobsTargetsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[AssociateTargetsWithJobResponse],
            error_mapper=associate_targets_with_job_error_mapper,
            request_options=request_options,
        )

    def cancel_job(
        self,
        job_id: str,
        body: JobsCancelRequest | JobsCancelRequestDict,
        *,
        force: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """Cancels a job.

        Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            force: <p>(Optional) If <code>true</code> job executions with status "IN_PROGRESS" and "QUEUED" are
                canceled, otherwise only job executions with status "QUEUED" are canceled. The default is
                <code>false</code>.</p> <p>Canceling a job which is "IN_PROGRESS", will cause a device which is
                executing the job to be unable to update the job execution status. Use caution and ensure that each
                device executing a job which is canceled is able to recover to a valid state.</p>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsCancelRequest | JobsCancelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    def create_job(
        self,
        job_id: str,
        body: JobsRequest | JobsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job.

        Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your Amazon Web Services account. We recommend using a
                UUID. Alpha-numeric characters, "-" and "_" are valid for use here.
            body: The request body.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsRequest | JobsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteJobErrorBody]:
        """Deletes a job and its related job executions.

        Deleting a job may take time, depending on the number of job executions created for the job and various other
        factors. While the job is being deleted, the status of the job will be shown as "DELETION_IN_PROGRESS".
        Attempting to delete or cancel a job whose status is already "DELETION_IN_PROGRESS" will result in an error.

        Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same time, or a LimitExceededException will occur.

        Requires permission to access the DeleteJob action.

        Args:
            job_id: <p>The ID of the job to be deleted.</p> <p>After a job deletion is completed, you may reuse this
                jobId when you create a new job. However, this is not recommended, and you must ensure that your devices
                are not using the jobId to refer to the deleted job.</p>
            force: <p>(Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete
                a job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default
                is false.</p> <note> <p>Deleting a job which is "IN_PROGRESS", will cause a device which is executing
                the job to be unable to access job information or update the job execution status. Use caution and
                ensure that each device executing a job which is deleted is able to recover to a valid state.</p>
                </note>
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    def describe_job(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Describes a job.

        Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    def get_job_document(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]:
        """Gets a job document.

        Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/job-document"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[GetJobDocumentResponse],
            error_mapper=get_job_document_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]:
        """Lists the job executions for a job.

        Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[JobExecutionStatusOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        *,
        status: JobStatusOrStr | None = None,
        target_selection: TargetSelectionOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs.

        Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: <p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after
                all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also
                be run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. </p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic
                thing group targets. By using continuous jobs, devices that join the group receive the job execution
                even after the job has been created.</p> </note>
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[JobStatusOrStr | None]("status", status),
                param[TargetSelectionOrStr | None]("targetSelection", target_selection),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("thingGroupName", thing_group_name),
                param[str | None]("thingGroupId", thing_group_id),
                param[str | None]("namespaceId", namespace_id),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def update_job(
        self,
        job_id: str,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateJobErrorBody]:
        """Updates supported fields of the specified job.

        Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsRequestUpdateJob | JobsRequestUpdateJobDict](body),
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_targets_with_job(
        self,
        job_id: str,
        body: JobsTargetsRequest | JobsTargetsRequestDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]:
        """Associates a group with a continuous job. The following criteria must be met:

        The job must have been created with the targetSelection field set to "CONTINUOUS".

        The job status must currently be "IN_PROGRESS".

        The total number of targets associated with a job must not exceed 100.

        Requires permission to access the AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{jobId}/targets"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsTargetsRequest | JobsTargetsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[AssociateTargetsWithJobResponse],
            error_mapper=associate_targets_with_job_error_mapper,
            request_options=request_options,
        )

    async def cancel_job(
        self,
        job_id: str,
        body: JobsCancelRequest | JobsCancelRequestDict,
        *,
        force: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """Cancels a job.

        Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            body: The request body.
            force: <p>(Optional) If <code>true</code> job executions with status "IN_PROGRESS" and "QUEUED" are
                canceled, otherwise only job executions with status "QUEUED" are canceled. The default is
                <code>false</code>.</p> <p>Canceling a job which is "IN_PROGRESS", will cause a device which is
                executing the job to be unable to update the job execution status. Use caution and ensure that each
                device executing a job which is canceled is able to recover to a valid state.</p>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsCancelRequest | JobsCancelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    async def create_job(
        self,
        job_id: str,
        body: JobsRequest | JobsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job.

        Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your Amazon Web Services account. We recommend using a
                UUID. Alpha-numeric characters, "-" and "_" are valid for use here.
            body: The request body.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsRequest | JobsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    async def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteJobErrorBody]:
        """Deletes a job and its related job executions.

        Deleting a job may take time, depending on the number of job executions created for the job and various other
        factors. While the job is being deleted, the status of the job will be shown as "DELETION_IN_PROGRESS".
        Attempting to delete or cancel a job whose status is already "DELETION_IN_PROGRESS" will result in an error.

        Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same time, or a LimitExceededException will occur.

        Requires permission to access the DeleteJob action.

        Args:
            job_id: <p>The ID of the job to be deleted.</p> <p>After a job deletion is completed, you may reuse this
                jobId when you create a new job. However, this is not recommended, and you must ensure that your devices
                are not using the jobId to refer to the deleted job.</p>
            force: <p>(Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete
                a job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default
                is false.</p> <note> <p>Deleting a job which is "IN_PROGRESS", will cause a device which is executing
                the job to be unable to access job information or update the job execution status. Use caution and
                ensure that each device executing a job which is deleted is able to recover to a valid state.</p>
                </note>
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    async def describe_job(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Describes a job.

        Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    async def get_job_document(
        self,
        job_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]:
        """Gets a job document.

        Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/job-document"),
            path_params=[param[str]("jobId", job_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[GetJobDocumentResponse],
            error_mapper=get_job_document_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]:
        """Lists the job executions for a job.

        Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[JobExecutionStatusOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        *,
        status: JobStatusOrStr | None = None,
        target_selection: TargetSelectionOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs.

        Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: <p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after
                all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also
                be run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. </p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic
                thing group targets. By using continuous jobs, devices that join the group receive the job execution
                even after the job has been created.</p> </note>
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[JobStatusOrStr | None]("status", status),
                param[TargetSelectionOrStr | None]("targetSelection", target_selection),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("thingGroupName", thing_group_name),
                param[str | None]("thingGroupId", thing_group_id),
                param[str | None]("namespaceId", namespace_id),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def update_job(
        self,
        job_id: str,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict,
        *,
        namespace_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateJobErrorBody]:
        """Updates supported fields of the specified job.

        Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            body: The request body.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[JobsRequestUpdateJob | JobsRequestUpdateJobDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )
