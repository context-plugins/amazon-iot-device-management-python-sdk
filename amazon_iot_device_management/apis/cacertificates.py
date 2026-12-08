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
from ..errors.list_ca_certificates_error import ListCaCertificatesErrorBody, list_ca_certificates_error_mapper
from ..models.list_ca_certificates_response import ListCaCertificatesResponse
from ..server.server import Server


class Cacertificates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacertificatesWithRawResponse(client, server, auth)

    def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCaCertificatesResponse:
        """Lists the CA certificates registered for your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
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
            self._with_raw_response.list_ca_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                template_name=template_name,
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
    def with_raw_response(self) -> CacertificatesWithRawResponse:
        return self._with_raw_response


class AsyncCacertificates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacertificatesWithRawResponse(client, server, auth)

    async def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCaCertificatesResponse:
        """Lists the CA certificates registered for your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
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
            await self._with_raw_response.list_ca_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                template_name=template_name,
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
    def with_raw_response(self) -> AsyncCacertificatesWithRawResponse:
        return self._with_raw_response


class CacertificatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]:
        """Lists the CA certificates registered for your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/cacertificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[str | None]("templateName", template_name),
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
            decoder=json_decoder[ListCaCertificatesResponse],
            error_mapper=list_ca_certificates_error_mapper,
            request_options=request_options,
        )


class AsyncCacertificatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]:
        """Lists the CA certificates registered for your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/cacertificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[str | None]("templateName", template_name),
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
            decoder=async_json_decoder[ListCaCertificatesResponse],
            error_mapper=list_ca_certificates_error_mapper,
            request_options=request_options,
        )
