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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_ota_update_error import CreateOtaUpdateErrorBody, create_ota_update_error_mapper
from ..errors.delete_ota_update_error import DeleteOtaUpdateErrorBody, delete_ota_update_error_mapper
from ..errors.get_ota_update_error import GetOtaUpdateErrorBody, get_ota_update_error_mapper
from ..errors.list_ota_updates_error import ListOtaUpdatesErrorBody, list_ota_updates_error_mapper
from ..models.create_ota_update_response import CreateOtaUpdateResponse
from ..models.enums.ota_update_status import OtaUpdateStatusOrStr
from ..models.get_ota_update_response import GetOtaUpdateResponse
from ..models.list_ota_updates_response import ListOtaUpdatesResponse
from ..models.ota_updates_request import OtaUpdatesRequest, OtaUpdatesRequestDict
from ..server.server import Server


class OtaUpdates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OtaUpdatesWithRawResponse(client, server, auth)

    def create_ota_update(
        self,
        ota_update_id: str,
        body: OtaUpdatesRequest | OtaUpdatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateOtaUpdateResponse:
        """Creates an IoT OTA update on a target group of things or groups.

        Requires permission to access the CreateOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to be created.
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
            ApiError: InvalidRequestException LimitExceededException ResourceNotFoundException
                ResourceAlreadyExistsException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_ota_update(
                ota_update_id,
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

    def delete_ota_update(
        self,
        ota_update_id: str,
        *,
        delete_stream: bool | None = None,
        force_delete_aws_job: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete an OTA update.

        Requires permission to access the DeleteOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to delete.
            delete_stream: When true, the stream created by the OTAUpdate process is deleted when the OTA update is
                deleted. Ignored if the stream specified in the OTAUpdate is supplied by the user.
            force_delete_aws_job: When true, deletes the IoT job created by the OTAUpdate process even if it is
                "IN_PROGRESS". Otherwise, if the job is not in a terminal state ("COMPLETED" or "CANCELED") an exception
                will occur. The default is false.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException UnauthorizedException
                InternalFailureException ServiceUnavailableException VersionConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_ota_update(
                ota_update_id,
                delete_stream=delete_stream,
                force_delete_aws_job=force_delete_aws_job,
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

    def get_ota_update(
        self,
        ota_update_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetOtaUpdateResponse:
        """Gets an OTA update.

        Requires permission to access the GetOTAUpdate action.

        Args:
            ota_update_id: The OTA update ID.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ota_update(
                ota_update_id,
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

    def list_ota_updates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        ota_update_status: OtaUpdateStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOtaUpdatesResponse:
        """Lists OTA updates.

        Requires permission to access the ListOTAUpdates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token used to retrieve the next set of results.
            ota_update_status: The OTA update job status.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_ota_updates(
                max_results=max_results,
                next_token=next_token,
                ota_update_status=ota_update_status,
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
    def with_raw_response(self) -> OtaUpdatesWithRawResponse:
        return self._with_raw_response


class AsyncOtaUpdates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOtaUpdatesWithRawResponse(client, server, auth)

    async def create_ota_update(
        self,
        ota_update_id: str,
        body: OtaUpdatesRequest | OtaUpdatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateOtaUpdateResponse:
        """Creates an IoT OTA update on a target group of things or groups.

        Requires permission to access the CreateOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to be created.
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
            ApiError: InvalidRequestException LimitExceededException ResourceNotFoundException
                ResourceAlreadyExistsException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_ota_update(
                ota_update_id,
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

    async def delete_ota_update(
        self,
        ota_update_id: str,
        *,
        delete_stream: bool | None = None,
        force_delete_aws_job: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete an OTA update.

        Requires permission to access the DeleteOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to delete.
            delete_stream: When true, the stream created by the OTAUpdate process is deleted when the OTA update is
                deleted. Ignored if the stream specified in the OTAUpdate is supplied by the user.
            force_delete_aws_job: When true, deletes the IoT job created by the OTAUpdate process even if it is
                "IN_PROGRESS". Otherwise, if the job is not in a terminal state ("COMPLETED" or "CANCELED") an exception
                will occur. The default is false.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException UnauthorizedException
                InternalFailureException ServiceUnavailableException VersionConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ota_update(
                ota_update_id,
                delete_stream=delete_stream,
                force_delete_aws_job=force_delete_aws_job,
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

    async def get_ota_update(
        self,
        ota_update_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetOtaUpdateResponse:
        """Gets an OTA update.

        Requires permission to access the GetOTAUpdate action.

        Args:
            ota_update_id: The OTA update ID.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ota_update(
                ota_update_id,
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

    async def list_ota_updates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        ota_update_status: OtaUpdateStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOtaUpdatesResponse:
        """Lists OTA updates.

        Requires permission to access the ListOTAUpdates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token used to retrieve the next set of results.
            ota_update_status: The OTA update job status.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException InternalFailureException
                ServiceUnavailableException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ota_updates(
                max_results=max_results,
                next_token=next_token,
                ota_update_status=ota_update_status,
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
    def with_raw_response(self) -> AsyncOtaUpdatesWithRawResponse:
        return self._with_raw_response


class OtaUpdatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ota_update(
        self,
        ota_update_id: str,
        body: OtaUpdatesRequest | OtaUpdatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOtaUpdateResponse, CreateOtaUpdateErrorBody]:
        """Creates an IoT OTA update on a target group of things or groups.

        Requires permission to access the CreateOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to be created.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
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
            body=json_body[OtaUpdatesRequest | OtaUpdatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateOtaUpdateResponse],
            error_mapper=create_ota_update_error_mapper,
            request_options=request_options,
        )

    def delete_ota_update(
        self,
        ota_update_id: str,
        *,
        delete_stream: bool | None = None,
        force_delete_aws_job: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteOtaUpdateErrorBody]:
        """Delete an OTA update.

        Requires permission to access the DeleteOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to delete.
            delete_stream: When true, the stream created by the OTAUpdate process is deleted when the OTA update is
                deleted. Ignored if the stream specified in the OTAUpdate is supplied by the user.
            force_delete_aws_job: When true, deletes the IoT job created by the OTAUpdate process even if it is
                "IN_PROGRESS". Otherwise, if the job is not in a terminal state ("COMPLETED" or "CANCELED") an exception
                will occur. The default is false.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
            query_params=[
                param[bool | None]("deleteStream", delete_stream),
                param[bool | None]("forceDeleteAWSJob", force_delete_aws_job),
            ],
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
            error_mapper=delete_ota_update_error_mapper,
            request_options=request_options,
        )

    def get_ota_update(
        self,
        ota_update_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOtaUpdateResponse, GetOtaUpdateErrorBody]:
        """Gets an OTA update.

        Requires permission to access the GetOTAUpdate action.

        Args:
            ota_update_id: The OTA update ID.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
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
            decoder=json_decoder[GetOtaUpdateResponse],
            error_mapper=get_ota_update_error_mapper,
            request_options=request_options,
        )

    def list_ota_updates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        ota_update_status: OtaUpdateStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOtaUpdatesResponse, ListOtaUpdatesErrorBody]:
        """Lists OTA updates.

        Requires permission to access the ListOTAUpdates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token used to retrieve the next set of results.
            ota_update_status: The OTA update job status.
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
            url_template=self._server.default("/otaUpdates"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[OtaUpdateStatusOrStr | None]("otaUpdateStatus", ota_update_status),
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
            decoder=json_decoder[ListOtaUpdatesResponse],
            error_mapper=list_ota_updates_error_mapper,
            request_options=request_options,
        )


class AsyncOtaUpdatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ota_update(
        self,
        ota_update_id: str,
        body: OtaUpdatesRequest | OtaUpdatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOtaUpdateResponse, CreateOtaUpdateErrorBody]:
        """Creates an IoT OTA update on a target group of things or groups.

        Requires permission to access the CreateOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to be created.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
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
            body=json_body[OtaUpdatesRequest | OtaUpdatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateOtaUpdateResponse],
            error_mapper=create_ota_update_error_mapper,
            request_options=request_options,
        )

    async def delete_ota_update(
        self,
        ota_update_id: str,
        *,
        delete_stream: bool | None = None,
        force_delete_aws_job: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteOtaUpdateErrorBody]:
        """Delete an OTA update.

        Requires permission to access the DeleteOTAUpdate action.

        Args:
            ota_update_id: The ID of the OTA update to delete.
            delete_stream: When true, the stream created by the OTAUpdate process is deleted when the OTA update is
                deleted. Ignored if the stream specified in the OTAUpdate is supplied by the user.
            force_delete_aws_job: When true, deletes the IoT job created by the OTAUpdate process even if it is
                "IN_PROGRESS". Otherwise, if the job is not in a terminal state ("COMPLETED" or "CANCELED") an exception
                will occur. The default is false.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
            query_params=[
                param[bool | None]("deleteStream", delete_stream),
                param[bool | None]("forceDeleteAWSJob", force_delete_aws_job),
            ],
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
            error_mapper=delete_ota_update_error_mapper,
            request_options=request_options,
        )

    async def get_ota_update(
        self,
        ota_update_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOtaUpdateResponse, GetOtaUpdateErrorBody]:
        """Gets an OTA update.

        Requires permission to access the GetOTAUpdate action.

        Args:
            ota_update_id: The OTA update ID.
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
            url_template=self._server.default("/otaUpdates/{otaUpdateId}"),
            path_params=[param[str]("otaUpdateId", ota_update_id)],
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
            decoder=async_json_decoder[GetOtaUpdateResponse],
            error_mapper=get_ota_update_error_mapper,
            request_options=request_options,
        )

    async def list_ota_updates(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        ota_update_status: OtaUpdateStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOtaUpdatesResponse, ListOtaUpdatesErrorBody]:
        """Lists OTA updates.

        Requires permission to access the ListOTAUpdates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token used to retrieve the next set of results.
            ota_update_status: The OTA update job status.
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
            url_template=self._server.default("/otaUpdates"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[OtaUpdateStatusOrStr | None]("otaUpdateStatus", ota_update_status),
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
            decoder=async_json_decoder[ListOtaUpdatesResponse],
            error_mapper=list_ota_updates_error_mapper,
            request_options=request_options,
        )
