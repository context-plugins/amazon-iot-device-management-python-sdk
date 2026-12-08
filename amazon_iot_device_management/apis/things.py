from __future__ import annotations

from typing import Any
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
from ..errors.attach_thing_principal_error import AttachThingPrincipalErrorBody, attach_thing_principal_error_mapper
from ..errors.cancel_job_execution_error import CancelJobExecutionErrorBody, cancel_job_execution_error_mapper
from ..errors.create_thing_error import CreateThingErrorBody, create_thing_error_mapper
from ..errors.delete_job_execution_error import DeleteJobExecutionErrorBody, delete_job_execution_error_mapper
from ..errors.delete_thing_error import DeleteThingErrorBody, delete_thing_error_mapper
from ..errors.describe_job_execution_error import DescribeJobExecutionErrorBody, describe_job_execution_error_mapper
from ..errors.describe_thing_error import DescribeThingErrorBody, describe_thing_error_mapper
from ..errors.detach_thing_principal_error import DetachThingPrincipalErrorBody, detach_thing_principal_error_mapper
from ..errors.list_job_executions_for_thing_error import (
    ListJobExecutionsForThingErrorBody,
    list_job_executions_for_thing_error_mapper,
)
from ..errors.list_thing_groups_for_thing_error import (
    ListThingGroupsForThingErrorBody,
    list_thing_groups_for_thing_error_mapper,
)
from ..errors.list_thing_principals_error import ListThingPrincipalsErrorBody, list_thing_principals_error_mapper
from ..errors.list_things_error import ListThingsErrorBody, list_things_error_mapper
from ..errors.register_thing_error import RegisterThingErrorBody, register_thing_error_mapper
from ..errors.update_thing_error import UpdateThingErrorBody, update_thing_error_mapper
from ..models.create_thing_response import CreateThingResponse
from ..models.describe_job_execution_response import DescribeJobExecutionResponse
from ..models.describe_thing_response import DescribeThingResponse
from ..models.enums.job_execution_status import JobExecutionStatusOrStr
from ..models.list_job_executions_for_thing_response import ListJobExecutionsForThingResponse
from ..models.list_thing_groups_for_thing_response import ListThingGroupsForThingResponse
from ..models.list_thing_principals_response import ListThingPrincipalsResponse
from ..models.list_things_response import ListThingsResponse
from ..models.register_thing_response import RegisterThingResponse
from ..models.things_jobs_cancel_request import ThingsJobsCancelRequest, ThingsJobsCancelRequestDict
from ..models.things_request import ThingsRequest, ThingsRequestDict
from ..models.things_request_register_thing import ThingsRequestRegisterThing, ThingsRequestRegisterThingDict
from ..models.things_request_update_thing import ThingsRequestUpdateThing, ThingsRequestUpdateThingDict
from ..server.server import Server


class Things:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThingsWithRawResponse(client, server, auth)

    def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities.

        Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.attach_thing_principal(
                thing_name,
                x_amzn_principal,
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

    def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict,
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
    ) -> None:
        """Cancels the execution of a job for a given thing.

        Requires permission to access the CancelJobExecution action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            body: The request body.
            force: <p>(Optional) If <code>true</code> the job execution will be canceled if it has status IN_PROGRESS or
                QUEUED, otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to
                cancel a job execution that is IN_PROGRESS, and you do not set <code>force</code> to <code>true</code>,
                then an <code>InvalidStateTransitionException</code> will be thrown. The default is
                <code>false</code>.</p> <p>Canceling a job execution which is "IN_PROGRESS", will cause the device to be
                unable to update the job execution status. Use caution and ensure that the device is able to recover to
                a valid state.</p>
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
                ThrottlingException ServiceUnavailableException VersionConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_job_execution(
                job_id,
                thing_name,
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

    def create_thing(
        self,
        thing_name: str,
        body: ThingsRequest | ThingsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThingResponse:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown.

        This is a control plane operation. See Authorization for information about authorizing control plane actions.

        Requires permission to access the CreateThing action.

        Args:
            thing_name: <p>The name of the thing to create.</p> <p>You can't change a thing's name after you create it.
                To change a thing's name, you must create a new thing, give it the new name, and then delete the old
                thing.</p>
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceAlreadyExistsException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_thing(
                thing_name,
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

    def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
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
        """Deletes a job execution.

        Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: <p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to
                the execution of a particular job on a particular device.</p> <p>Note that once a job execution is
                deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct
                value here.</p>
            force: <p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can
                only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED"
                or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution
                which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job
                execution status. Use caution and ensure that the device is able to recover to a valid state.</p>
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
                ThrottlingException ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_job_execution(
                job_id,
                thing_name,
                execution_number,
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

    def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist.

        Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the <code>DeleteThing</code>
                request is rejected with a <code>VersionConflictException</code>.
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
            ApiError: ResourceNotFoundException VersionConflictException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_thing(
                thing_name,
                expected_version=expected_version,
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

    def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution.

        Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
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
            self._with_raw_response.describe_job_execution(
                job_id,
                thing_name,
                execution_number=execution_number,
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

    def describe_thing(
        self,
        thing_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeThingResponse:
        """Gets information about the specified thing.

        Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_thing(
                thing_name,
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

    def detach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        This call is asynchronous. It might take several seconds for the detachment to propagate.

        Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.detach_thing_principal(
                thing_name,
                x_amzn_principal,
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

    def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing.

        Requires permission to access the ListJobExecutionsForThing action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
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
            self._with_raw_response.list_job_executions_for_thing(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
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

    def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs.

        Requires permission to access the ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return at one time.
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
            ApiError: InvalidRequestException InternalFailureException ResourceNotFoundException ThrottlingException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_groups_for_thing(
                thing_name,
                next_token=next_token,
                max_results=max_results,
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

    def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsResponse:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_principals(
                thing_name,
                next_token=next_token,
                max_results=max_results,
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

    def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsResponse:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide.

        Requires permission to access the ListThings action.

        You will not be charged for calling this API if an Access denied error is returned. You will also not be charged
        if no attributes or pagination token was provided in request and no pagination token and no results were
        returned.

        Args:
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: <p>When <code>true</code>, the action returns the thing resources with attribute
                values that start with the <code>attributeValue</code> provided.</p> <p>When <code>false</code>, or not
                present, the action returns only the thing resources with attribute values that match the entire
                <code>attributeValue</code> provided. </p>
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_things(
                next_token=next_token,
                max_results=max_results,
                attribute_name=attribute_name,
                attribute_value=attribute_value,
                thing_type_name=thing_type_name,
                use_prefix_attribute_value=use_prefix_attribute_value,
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

    def register_thing(
        self,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterThingResponse:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary.

        Requires permission to access the RegisterThing action.

        Args:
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
            ApiError: InternalFailureException ServiceUnavailableException InvalidRequestException UnauthorizedException
                ThrottlingException ConflictingResourceUpdateException ResourceRegistrationFailureException ``error`` is
                ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.register_thing(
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

    def update_thing(
        self,
        thing_name: str,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the data for a thing.

        Requires permission to access the UpdateThing action.

        Args:
            thing_name: <p>The name of the thing to update.</p> <p>You can't change a thing's name. To change a thing's
                name, you must create a new thing, give it the new name, and then delete the old thing.</p>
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
            ApiError: InvalidRequestException VersionConflictException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_thing(
                thing_name,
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

    @property
    def with_raw_response(self) -> ThingsWithRawResponse:
        return self._with_raw_response


class AsyncThings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThingsWithRawResponse(client, server, auth)

    async def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities.

        Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.attach_thing_principal(
                thing_name,
                x_amzn_principal,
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

    async def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict,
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
    ) -> None:
        """Cancels the execution of a job for a given thing.

        Requires permission to access the CancelJobExecution action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            body: The request body.
            force: <p>(Optional) If <code>true</code> the job execution will be canceled if it has status IN_PROGRESS or
                QUEUED, otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to
                cancel a job execution that is IN_PROGRESS, and you do not set <code>force</code> to <code>true</code>,
                then an <code>InvalidStateTransitionException</code> will be thrown. The default is
                <code>false</code>.</p> <p>Canceling a job execution which is "IN_PROGRESS", will cause the device to be
                unable to update the job execution status. Use caution and ensure that the device is able to recover to
                a valid state.</p>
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
                ThrottlingException ServiceUnavailableException VersionConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job_execution(
                job_id,
                thing_name,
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

    async def create_thing(
        self,
        thing_name: str,
        body: ThingsRequest | ThingsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThingResponse:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown.

        This is a control plane operation. See Authorization for information about authorizing control plane actions.

        Requires permission to access the CreateThing action.

        Args:
            thing_name: <p>The name of the thing to create.</p> <p>You can't change a thing's name after you create it.
                To change a thing's name, you must create a new thing, give it the new name, and then delete the old
                thing.</p>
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceAlreadyExistsException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_thing(
                thing_name,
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

    async def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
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
        """Deletes a job execution.

        Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: <p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to
                the execution of a particular job on a particular device.</p> <p>Note that once a job execution is
                deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct
                value here.</p>
            force: <p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can
                only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED"
                or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution
                which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job
                execution status. Use caution and ensure that the device is able to recover to a valid state.</p>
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
                ThrottlingException ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job_execution(
                job_id,
                thing_name,
                execution_number,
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

    async def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist.

        Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the <code>DeleteThing</code>
                request is rejected with a <code>VersionConflictException</code>.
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
            ApiError: ResourceNotFoundException VersionConflictException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_thing(
                thing_name,
                expected_version=expected_version,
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

    async def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution.

        Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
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
            await self._with_raw_response.describe_job_execution(
                job_id,
                thing_name,
                execution_number=execution_number,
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

    async def describe_thing(
        self,
        thing_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeThingResponse:
        """Gets information about the specified thing.

        Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_thing(
                thing_name,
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

    async def detach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        This call is asynchronous. It might take several seconds for the detachment to propagate.

        Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            ApiError: ResourceNotFoundException InvalidRequestException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.detach_thing_principal(
                thing_name,
                x_amzn_principal,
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

    async def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing.

        Requires permission to access the ListJobExecutionsForThing action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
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
            await self._with_raw_response.list_job_executions_for_thing(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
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

    async def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs.

        Requires permission to access the ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return at one time.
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
            ApiError: InvalidRequestException InternalFailureException ResourceNotFoundException ThrottlingException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_groups_for_thing(
                thing_name,
                next_token=next_token,
                max_results=max_results,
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

    async def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingPrincipalsResponse:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_principals(
                thing_name,
                next_token=next_token,
                max_results=max_results,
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

    async def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsResponse:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide.

        Requires permission to access the ListThings action.

        You will not be charged for calling this API if an Access denied error is returned. You will also not be charged
        if no attributes or pagination token was provided in request and no pagination token and no results were
        returned.

        Args:
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: <p>When <code>true</code>, the action returns the thing resources with attribute
                values that start with the <code>attributeValue</code> provided.</p> <p>When <code>false</code>, or not
                present, the action returns only the thing resources with attribute values that match the entire
                <code>attributeValue</code> provided. </p>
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_things(
                next_token=next_token,
                max_results=max_results,
                attribute_name=attribute_name,
                attribute_value=attribute_value,
                thing_type_name=thing_type_name,
                use_prefix_attribute_value=use_prefix_attribute_value,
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

    async def register_thing(
        self,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterThingResponse:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary.

        Requires permission to access the RegisterThing action.

        Args:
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
            ApiError: InternalFailureException ServiceUnavailableException InvalidRequestException UnauthorizedException
                ThrottlingException ConflictingResourceUpdateException ResourceRegistrationFailureException ``error`` is
                ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.register_thing(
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

    async def update_thing(
        self,
        thing_name: str,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the data for a thing.

        Requires permission to access the UpdateThing action.

        Args:
            thing_name: <p>The name of the thing to update.</p> <p>You can't change a thing's name. To change a thing's
                name, you must create a new thing, give it the new name, and then delete the old thing.</p>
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
            ApiError: InvalidRequestException VersionConflictException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_thing(
                thing_name,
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

    @property
    def with_raw_response(self) -> AsyncThingsWithRawResponse:
        return self._with_raw_response


class ThingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities.

        Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            url_template=self._server.default("/things/{thingName}/principals#x-amzn-principal"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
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
            decoder=json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal_error_mapper,
            request_options=request_options,
        )

    def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict,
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
    ) -> ApiResult[None, CancelJobExecutionErrorBody]:
        """Cancels the execution of a job for a given thing.

        Requires permission to access the CancelJobExecution action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            body: The request body.
            force: <p>(Optional) If <code>true</code> the job execution will be canceled if it has status IN_PROGRESS or
                QUEUED, otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to
                cancel a job execution that is IN_PROGRESS, and you do not set <code>force</code> to <code>true</code>,
                then an <code>InvalidStateTransitionException</code> will be thrown. The default is
                <code>false</code>.</p> <p>Canceling a job execution which is "IN_PROGRESS", will cause the device to be
                unable to update the job execution status. Use caution and ensure that the device is able to recover to
                a valid state.</p>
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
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
            body=json_body[ThingsJobsCancelRequest | ThingsJobsCancelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=cancel_job_execution_error_mapper,
            request_options=request_options,
        )

    def create_thing(
        self,
        thing_name: str,
        body: ThingsRequest | ThingsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingResponse, CreateThingErrorBody]:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown.

        This is a control plane operation. See Authorization for information about authorizing control plane actions.

        Requires permission to access the CreateThing action.

        Args:
            thing_name: <p>The name of the thing to create.</p> <p>You can't change a thing's name after you create it.
                To change a thing's name, you must create a new thing, give it the new name, and then delete the old
                thing.</p>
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
            http_method="POST",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            body=json_body[ThingsRequest | ThingsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateThingResponse],
            error_mapper=create_thing_error_mapper,
            request_options=request_options,
        )

    def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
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
    ) -> ApiResult[None, DeleteJobExecutionErrorBody]:
        """Deletes a job execution.

        Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: <p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to
                the execution of a particular job on a particular device.</p> <p>Note that once a job execution is
                deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct
                value here.</p>
            force: <p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can
                only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED"
                or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution
                which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job
                execution status. Use caution and ensure that the device is able to recover to a valid state.</p>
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}"),
            path_params=[
                param[str]("jobId", job_id),
                param[str]("thingName", thing_name),
                param[int]("executionNumber", execution_number),
            ],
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
            error_mapper=delete_job_execution_error_mapper,
            request_options=request_options,
        )

    def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingErrorBody]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist.

        Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the <code>DeleteThing</code>
                request is rejected with a <code>VersionConflictException</code>.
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
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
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
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_thing_error_mapper,
            request_options=request_options,
        )

    def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]:
        """Describes a job execution.

        Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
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
            decoder=json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution_error_mapper,
            request_options=request_options,
        )

    def describe_thing(
        self,
        thing_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeThingResponse, DescribeThingErrorBody]:
        """Gets information about the specified thing.

        Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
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
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            decoder=json_decoder[DescribeThingResponse],
            error_mapper=describe_thing_error_mapper,
            request_options=request_options,
        )

    def detach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        This call is asynchronous. It might take several seconds for the detachment to propagate.

        Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            url_template=self._server.default("/things/{thingName}/principals#x-amzn-principal"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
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
            decoder=json_decoder[dict[str, Any]],
            error_mapper=detach_thing_principal_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]:
        """Lists the job executions for the specified thing.

        Requires permission to access the ListJobExecutionsForThing action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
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
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[JobExecutionStatusOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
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
            decoder=json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing_error_mapper,
            request_options=request_options,
        )

    def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]:
        """List the thing groups to which the specified thing belongs.

        Requires permission to access the ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return at one time.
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
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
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
            decoder=json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )

    def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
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
            decoder=json_decoder[ListThingPrincipalsResponse],
            error_mapper=list_thing_principals_error_mapper,
            request_options=request_options,
        )

    def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsResponse, ListThingsErrorBody]:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide.

        Requires permission to access the ListThings action.

        You will not be charged for calling this API if an Access denied error is returned. You will also not be charged
        if no attributes or pagination token was provided in request and no pagination token and no results were
        returned.

        Args:
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: <p>When <code>true</code>, the action returns the thing resources with attribute
                values that start with the <code>attributeValue</code> provided.</p> <p>When <code>false</code>, or not
                present, the action returns only the thing resources with attribute values that match the entire
                <code>attributeValue</code> provided. </p>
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
            url_template=self._server.default("/things"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("attributeName", attribute_name),
                param[str | None]("attributeValue", attribute_value),
                param[str | None]("thingTypeName", thing_type_name),
                param[bool | None]("usePrefixAttributeValue", use_prefix_attribute_value),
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
            decoder=json_decoder[ListThingsResponse],
            error_mapper=list_things_error_mapper,
            request_options=request_options,
        )

    def register_thing(
        self,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterThingResponse, RegisterThingErrorBody]:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary.

        Requires permission to access the RegisterThing action.

        Args:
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
            http_method="POST",
            url_template=self._server.default("/things"),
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
            body=json_body[ThingsRequestRegisterThing | ThingsRequestRegisterThingDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[RegisterThingResponse],
            error_mapper=register_thing_error_mapper,
            request_options=request_options,
        )

    def update_thing(
        self,
        thing_name: str,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingErrorBody]:
        """Updates the data for a thing.

        Requires permission to access the UpdateThing action.

        Args:
            thing_name: <p>The name of the thing to update.</p> <p>You can't change a thing's name. To change a thing's
                name, you must create a new thing, give it the new name, and then delete the old thing.</p>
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
            http_method="PATCH",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            body=json_body[ThingsRequestUpdateThing | ThingsRequestUpdateThingDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_thing_error_mapper,
            request_options=request_options,
        )


class AsyncThingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]:
        """Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon
        Cognito identities or federated identities.

        Requires permission to access the AttachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            url_template=self._server.default("/things/{thingName}/principals#x-amzn-principal"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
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
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=attach_thing_principal_error_mapper,
            request_options=request_options,
        )

    async def cancel_job_execution(
        self,
        job_id: str,
        thing_name: str,
        body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict,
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
    ) -> ApiResult[None, CancelJobExecutionErrorBody]:
        """Cancels the execution of a job for a given thing.

        Requires permission to access the CancelJobExecution action.

        Args:
            job_id: The ID of the job to be canceled.
            thing_name: The name of the thing whose execution of the job will be canceled.
            body: The request body.
            force: <p>(Optional) If <code>true</code> the job execution will be canceled if it has status IN_PROGRESS or
                QUEUED, otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to
                cancel a job execution that is IN_PROGRESS, and you do not set <code>force</code> to <code>true</code>,
                then an <code>InvalidStateTransitionException</code> will be thrown. The default is
                <code>false</code>.</p> <p>Canceling a job execution which is "IN_PROGRESS", will cause the device to be
                unable to update the job execution status. Use caution and ensure that the device is able to recover to
                a valid state.</p>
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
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
            body=json_body[ThingsJobsCancelRequest | ThingsJobsCancelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=cancel_job_execution_error_mapper,
            request_options=request_options,
        )

    async def create_thing(
        self,
        thing_name: str,
        body: ThingsRequest | ThingsRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingResponse, CreateThingErrorBody]:
        """Creates a thing record in the registry. If this call is made multiple times using the same thing name and
        configuration, the call will succeed. If this call is made with the same thing name but different configuration
        a ResourceAlreadyExistsException is thrown.

        This is a control plane operation. See Authorization for information about authorizing control plane actions.

        Requires permission to access the CreateThing action.

        Args:
            thing_name: <p>The name of the thing to create.</p> <p>You can't change a thing's name after you create it.
                To change a thing's name, you must create a new thing, give it the new name, and then delete the old
                thing.</p>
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
            http_method="POST",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            body=json_body[ThingsRequest | ThingsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateThingResponse],
            error_mapper=create_thing_error_mapper,
            request_options=request_options,
        )

    async def delete_job_execution(
        self,
        job_id: str,
        thing_name: str,
        execution_number: int,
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
    ) -> ApiResult[None, DeleteJobExecutionErrorBody]:
        """Deletes a job execution.

        Requires permission to access the DeleteJobExecution action.

        Args:
            job_id: The ID of the job whose execution on a particular device will be deleted.
            thing_name: The name of the thing whose job execution will be deleted.
            execution_number: <p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to
                the execution of a particular job on a particular device.</p> <p>Note that once a job execution is
                deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct
                value here.</p>
            force: <p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can
                only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED"
                or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution
                which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job
                execution status. Use caution and ensure that the device is able to recover to a valid state.</p>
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}"),
            path_params=[
                param[str]("jobId", job_id),
                param[str]("thingName", thing_name),
                param[int]("executionNumber", execution_number),
            ],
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
            error_mapper=delete_job_execution_error_mapper,
            request_options=request_options,
        )

    async def delete_thing(
        self,
        thing_name: str,
        *,
        expected_version: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingErrorBody]:
        """Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify
        a thing that doesn't exist.

        Requires permission to access the DeleteThing action.

        Args:
            thing_name: The name of the thing to delete.
            expected_version: The expected version of the thing record in the registry. If the version of the record in
                the registry does not match the expected version specified in the request, the <code>DeleteThing</code>
                request is rejected with a <code>VersionConflictException</code>.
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
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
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
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_thing_error_mapper,
            request_options=request_options,
        )

    async def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]:
        """Describes a job execution.

        Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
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
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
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
            decoder=async_json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution_error_mapper,
            request_options=request_options,
        )

    async def describe_thing(
        self,
        thing_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeThingResponse, DescribeThingErrorBody]:
        """Gets information about the specified thing.

        Requires permission to access the DescribeThing action.

        Args:
            thing_name: The name of the thing.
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
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            decoder=async_json_decoder[DescribeThingResponse],
            error_mapper=describe_thing_error_mapper,
            request_options=request_options,
        )

    async def detach_thing_principal(
        self,
        thing_name: str,
        x_amzn_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]:
        """Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        This call is asynchronous. It might take several seconds for the detachment to propagate.

        Requires permission to access the DetachThingPrincipal action.

        Args:
            thing_name: The name of the thing.
            x_amzn_principal: If the principal is a certificate, this value must be ARN of the certificate. If the
                principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity.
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
            url_template=self._server.default("/things/{thingName}/principals#x-amzn-principal"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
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
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=detach_thing_principal_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: JobExecutionStatusOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]:
        """Lists the job executions for the specified thing.

        Requires permission to access the ListJobExecutionsForThing action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you
                specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics
                that contain the value in the following format.</p> <p>
                <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p>
                <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note>
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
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
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[JobExecutionStatusOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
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
            decoder=async_json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing_error_mapper,
            request_options=request_options,
        )

    async def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]:
        """List the thing groups to which the specified thing belongs.

        Requires permission to access the ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return at one time.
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
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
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
            decoder=async_json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )

    async def list_thing_principals(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]:
        """Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListThingPrincipals action.

        Args:
            thing_name: The name of the thing.
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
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
            url_template=self._server.default("/things/{thingName}/principals"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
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
            decoder=async_json_decoder[ListThingPrincipalsResponse],
            error_mapper=list_thing_principals_error_mapper,
            request_options=request_options,
        )

    async def list_things(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        attribute_name: str | None = None,
        attribute_value: str | None = None,
        thing_type_name: str | None = None,
        use_prefix_attribute_value: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsResponse, ListThingsErrorBody]:
        """Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example,
        calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that
        contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web
        Services IoT Core Developer Guide.

        Requires permission to access the ListThings action.

        You will not be charged for calling this API if an Access denied error is returned. You will also not be charged
        if no attributes or pagination token was provided in request and no pagination token and no results were
        returned.

        Args:
            next_token: To retrieve the next set of results, the <code>nextToken</code> value from a previous response;
                otherwise <b>null</b> to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            attribute_name: The attribute name used to search for things.
            attribute_value: The attribute value used to search for things.
            thing_type_name: The name of the thing type used to search for things.
            use_prefix_attribute_value: <p>When <code>true</code>, the action returns the thing resources with attribute
                values that start with the <code>attributeValue</code> provided.</p> <p>When <code>false</code>, or not
                present, the action returns only the thing resources with attribute values that match the entire
                <code>attributeValue</code> provided. </p>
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
            url_template=self._server.default("/things"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("attributeName", attribute_name),
                param[str | None]("attributeValue", attribute_value),
                param[str | None]("thingTypeName", thing_type_name),
                param[bool | None]("usePrefixAttributeValue", use_prefix_attribute_value),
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
            decoder=async_json_decoder[ListThingsResponse],
            error_mapper=list_things_error_mapper,
            request_options=request_options,
        )

    async def register_thing(
        self,
        body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterThingResponse, RegisterThingErrorBody]:
        """Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls
        might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web
        Services Customer Support to raise your throttling limits if necessary.

        Requires permission to access the RegisterThing action.

        Args:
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
            http_method="POST",
            url_template=self._server.default("/things"),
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
            body=json_body[ThingsRequestRegisterThing | ThingsRequestRegisterThingDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[RegisterThingResponse],
            error_mapper=register_thing_error_mapper,
            request_options=request_options,
        )

    async def update_thing(
        self,
        thing_name: str,
        body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingErrorBody]:
        """Updates the data for a thing.

        Requires permission to access the UpdateThing action.

        Args:
            thing_name: <p>The name of the thing to update.</p> <p>You can't change a thing's name. To change a thing's
                name, you must create a new thing, give it the new name, and then delete the old thing.</p>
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
            http_method="PATCH",
            url_template=self._server.default("/things/{thingName}"),
            path_params=[param[str]("thingName", thing_name)],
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
            body=json_body[ThingsRequestUpdateThing | ThingsRequestUpdateThingDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_thing_error_mapper,
            request_options=request_options,
        )
