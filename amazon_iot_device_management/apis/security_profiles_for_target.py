from __future__ import annotations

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
from ..errors.list_security_profiles_for_target_error import (
    ListSecurityProfilesForTargetErrorBody,
    list_security_profiles_for_target_error_mapper,
)
from ..models.list_security_profiles_for_target_response import ListSecurityProfilesForTargetResponse
from ..server.server import Server


class SecurityProfilesForTarget:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityProfilesForTargetWithRawResponse(client, server, auth)

    def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesForTargetResponse:
        """Lists the Device Defender security profiles attached to a target (thing group).

        Requires permission to access the ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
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
            ApiError: InvalidRequestException ThrottlingException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_security_profiles_for_target(
                security_profile_target_arn,
                next_token=next_token,
                max_results=max_results,
                recursive=recursive,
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
    def with_raw_response(self) -> SecurityProfilesForTargetWithRawResponse:
        return self._with_raw_response


class AsyncSecurityProfilesForTarget:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityProfilesForTargetWithRawResponse(client, server, auth)

    async def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesForTargetResponse:
        """Lists the Device Defender security profiles attached to a target (thing group).

        Requires permission to access the ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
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
            ApiError: InvalidRequestException ThrottlingException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_profiles_for_target(
                security_profile_target_arn,
                next_token=next_token,
                max_results=max_results,
                recursive=recursive,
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
    def with_raw_response(self) -> AsyncSecurityProfilesForTargetWithRawResponse:
        return self._with_raw_response


class SecurityProfilesForTargetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]:
        """Lists the Device Defender security profiles attached to a target (thing group).

        Requires permission to access the ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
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
            url_template=self._server.default("/security-profiles-for-target#securityProfileTargetArn"),
            query_params=[
                param[str]("securityProfileTargetArn", security_profile_target_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("recursive", recursive),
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
            decoder=json_decoder[ListSecurityProfilesForTargetResponse],
            error_mapper=list_security_profiles_for_target_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityProfilesForTargetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_security_profiles_for_target(
        self,
        security_profile_target_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        recursive: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]:
        """Lists the Device Defender security profiles attached to a target (thing group).

        Requires permission to access the ListSecurityProfilesForTarget action.

        Args:
            security_profile_target_arn: The ARN of the target (thing group) whose attached security profiles you want
                to get.
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time.
            recursive: If true, return child groups too.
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
            url_template=self._server.default("/security-profiles-for-target#securityProfileTargetArn"),
            query_params=[
                param[str]("securityProfileTargetArn", security_profile_target_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[bool | None]("recursive", recursive),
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
            decoder=async_json_decoder[ListSecurityProfilesForTargetResponse],
            error_mapper=list_security_profiles_for_target_error_mapper,
            request_options=request_options,
        )
