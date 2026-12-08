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
from ..errors.list_principal_things_error import ListPrincipalThingsErrorBody, list_principal_things_error_mapper
from ..models.list_principal_things_response import ListPrincipalThingsResponse
from ..server.server import Server


class Principals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PrincipalsWithRawResponse(client, server, auth)

    def list_principal_things(
        self,
        x_amzn_principal: str,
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
    ) -> ListPrincipalThingsResponse:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            self._with_raw_response.list_principal_things(
                x_amzn_principal,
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

    @property
    def with_raw_response(self) -> PrincipalsWithRawResponse:
        return self._with_raw_response


class AsyncPrincipals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPrincipalsWithRawResponse(client, server, auth)

    async def list_principal_things(
        self,
        x_amzn_principal: str,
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
    ) -> ListPrincipalThingsResponse:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            await self._with_raw_response.list_principal_things(
                x_amzn_principal,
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

    @property
    def with_raw_response(self) -> AsyncPrincipalsWithRawResponse:
        return self._with_raw_response


class PrincipalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_principal_things(
        self,
        x_amzn_principal: str,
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
    ) -> ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            url_template=self._server.default("/principals/things#x-amzn-principal"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListPrincipalThingsResponse],
            error_mapper=list_principal_things_error_mapper,
            request_options=request_options,
        )


class AsyncPrincipalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_principal_things(
        self,
        x_amzn_principal: str,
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
    ) -> ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]:
        """Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users,
        groups, and roles, Amazon Cognito identities or federated identities.

        Requires permission to access the ListPrincipalThings action.

        Args:
            x_amzn_principal: The principal.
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
            url_template=self._server.default("/principals/things#x-amzn-principal"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[
                param[str]("x-amzn-principal", x_amzn_principal),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListPrincipalThingsResponse],
            error_mapper=list_principal_things_error_mapper,
            request_options=request_options,
        )
