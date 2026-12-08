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
from ..errors.describe_endpoint_error import DescribeEndpointErrorBody, describe_endpoint_error_mapper
from ..models.describe_endpoint_response import DescribeEndpointResponse
from ..server.server import Server


class Endpoint:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointWithRawResponse(client, server, auth)

    def describe_endpoint(
        self,
        *,
        endpoint_type: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeEndpointResponse:
        """Returns a unique endpoint specific to the Amazon Web Services account making the call.

        Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: <p>The endpoint type. Valid endpoint types include:</p> <ul> <li> <p> <code>iot:Data</code> -
                Returns a VeriSign signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Data-ATS</code> -
                Returns an ATS signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:CredentialProvider</code> -
                Returns an IoT credentials provider API endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Jobs</code> -
                Returns an IoT device management Jobs API endpoint.</p> </li> </ul> <p>We strongly recommend that
                customers use the newer <code>iot:Data-ATS</code> endpoint type to avoid issues related to the
                widespread distrust of Symantec certificate authorities.</p>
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
            ApiError: InternalFailureException InvalidRequestException UnauthorizedException ThrottlingException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_endpoint(
                endpoint_type=endpoint_type,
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
    def with_raw_response(self) -> EndpointWithRawResponse:
        return self._with_raw_response


class AsyncEndpoint:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointWithRawResponse(client, server, auth)

    async def describe_endpoint(
        self,
        *,
        endpoint_type: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeEndpointResponse:
        """Returns a unique endpoint specific to the Amazon Web Services account making the call.

        Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: <p>The endpoint type. Valid endpoint types include:</p> <ul> <li> <p> <code>iot:Data</code> -
                Returns a VeriSign signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Data-ATS</code> -
                Returns an ATS signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:CredentialProvider</code> -
                Returns an IoT credentials provider API endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Jobs</code> -
                Returns an IoT device management Jobs API endpoint.</p> </li> </ul> <p>We strongly recommend that
                customers use the newer <code>iot:Data-ATS</code> endpoint type to avoid issues related to the
                widespread distrust of Symantec certificate authorities.</p>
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
            ApiError: InternalFailureException InvalidRequestException UnauthorizedException ThrottlingException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_endpoint(
                endpoint_type=endpoint_type,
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
    def with_raw_response(self) -> AsyncEndpointWithRawResponse:
        return self._with_raw_response


class EndpointWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_endpoint(
        self,
        *,
        endpoint_type: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]:
        """Returns a unique endpoint specific to the Amazon Web Services account making the call.

        Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: <p>The endpoint type. Valid endpoint types include:</p> <ul> <li> <p> <code>iot:Data</code> -
                Returns a VeriSign signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Data-ATS</code> -
                Returns an ATS signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:CredentialProvider</code> -
                Returns an IoT credentials provider API endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Jobs</code> -
                Returns an IoT device management Jobs API endpoint.</p> </li> </ul> <p>We strongly recommend that
                customers use the newer <code>iot:Data-ATS</code> endpoint type to avoid issues related to the
                widespread distrust of Symantec certificate authorities.</p>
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
            url_template=self._server.default("/endpoint"),
            query_params=[param[str | None]("endpointType", endpoint_type)],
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
            decoder=json_decoder[DescribeEndpointResponse],
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_endpoint(
        self,
        *,
        endpoint_type: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]:
        """Returns a unique endpoint specific to the Amazon Web Services account making the call.

        Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: <p>The endpoint type. Valid endpoint types include:</p> <ul> <li> <p> <code>iot:Data</code> -
                Returns a VeriSign signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Data-ATS</code> -
                Returns an ATS signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:CredentialProvider</code> -
                Returns an IoT credentials provider API endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Jobs</code> -
                Returns an IoT device management Jobs API endpoint.</p> </li> </ul> <p>We strongly recommend that
                customers use the newer <code>iot:Data-ATS</code> endpoint type to avoid issues related to the
                widespread distrust of Symantec certificate authorities.</p>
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
            url_template=self._server.default("/endpoint"),
            query_params=[param[str | None]("endpointType", endpoint_type)],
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
            decoder=async_json_decoder[DescribeEndpointResponse],
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )
