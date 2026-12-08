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
from ..errors.list_policy_principals_error import ListPolicyPrincipalsErrorBody, list_policy_principals_error_mapper
from ..models.list_policy_principals_response import ListPolicyPrincipalsResponse
from ..server.server import Server


class PolicyPrincipals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyPrincipalsWithRawResponse(client, server, auth)

    def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyPrincipalsResponse:
        """Lists the principals associated with the specified policy.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListTargetsForPolicy instead.

        Requires permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            self._with_raw_response.list_policy_principals(
                x_amzn_iot_policy,
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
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
    def with_raw_response(self) -> PolicyPrincipalsWithRawResponse:
        return self._with_raw_response


class AsyncPolicyPrincipals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyPrincipalsWithRawResponse(client, server, auth)

    async def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyPrincipalsResponse:
        """Lists the principals associated with the specified policy.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListTargetsForPolicy instead.

        Requires permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            await self._with_raw_response.list_policy_principals(
                x_amzn_iot_policy,
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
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
    def with_raw_response(self) -> AsyncPolicyPrincipalsWithRawResponse:
        return self._with_raw_response


class PolicyPrincipalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]:
        """Lists the principals associated with the specified policy.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListTargetsForPolicy instead.

        Requires permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            url_template=self._server.default("/policy-principals#x-amzn-iot-policy"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[
                param[str]("x-amzn-iot-policy", x_amzn_iot_policy),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListPolicyPrincipalsResponse],
            error_mapper=list_policy_principals_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyPrincipalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]:
        """Lists the principals associated with the specified policy.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListTargetsForPolicy instead.

        Requires permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            url_template=self._server.default("/policy-principals#x-amzn-iot-policy"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[
                param[str]("x-amzn-iot-policy", x_amzn_iot_policy),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListPolicyPrincipalsResponse],
            error_mapper=list_policy_principals_error_mapper,
            request_options=request_options,
        )
