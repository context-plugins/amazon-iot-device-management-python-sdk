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
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_attached_policies_error import ListAttachedPoliciesErrorBody, list_attached_policies_error_mapper
from ..models.list_attached_policies_response import ListAttachedPoliciesResponse
from ..server.server import Server


class AttachedPolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttachedPoliciesWithRawResponse(client, server, auth)

    def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachedPoliciesResponse:
        """Lists the policies attached to the specified thing group.

        Requires permission to access the ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
                ServiceUnavailableException InternalFailureException LimitExceededException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_attached_policies(
                target,
                recursive=recursive,
                marker=marker,
                page_size=page_size,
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
    def with_raw_response(self) -> AttachedPoliciesWithRawResponse:
        return self._with_raw_response


class AsyncAttachedPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttachedPoliciesWithRawResponse(client, server, auth)

    async def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachedPoliciesResponse:
        """Lists the policies attached to the specified thing group.

        Requires permission to access the ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
                ServiceUnavailableException InternalFailureException LimitExceededException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_attached_policies(
                target,
                recursive=recursive,
                marker=marker,
                page_size=page_size,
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
    def with_raw_response(self) -> AsyncAttachedPoliciesWithRawResponse:
        return self._with_raw_response


class AttachedPoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]:
        """Lists the policies attached to the specified thing group.

        Requires permission to access the ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
            url_template=self._server.default("/attached-policies/{target}"),
            path_params=[param[str]("target", target)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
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
            decoder=json_decoder[ListAttachedPoliciesResponse],
            error_mapper=list_attached_policies_error_mapper,
            request_options=request_options,
        )


class AsyncAttachedPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]:
        """Lists the policies attached to the specified thing group.

        Requires permission to access the ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
            url_template=self._server.default("/attached-policies/{target}"),
            path_params=[param[str]("target", target)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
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
            decoder=async_json_decoder[ListAttachedPoliciesResponse],
            error_mapper=list_attached_policies_error_mapper,
            request_options=request_options,
        )
