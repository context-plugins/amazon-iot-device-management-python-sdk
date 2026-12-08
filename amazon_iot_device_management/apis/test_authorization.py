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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.test_authorization_error import TestAuthorizationErrorBody, test_authorization_error_mapper
from ..models.test_authorization_request import TestAuthorizationRequest, TestAuthorizationRequestDict
from ..models.test_authorization_response import TestAuthorizationResponse
from ..server.server import Server


class TestAuthorization:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TestAuthorizationWithRawResponse(client, server, auth)

    def test_authorization(
        self,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict,
        *,
        client_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestAuthorizationResponse:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway.

        Requires permission to access the TestAuthorization action.

        Args:
            body: The request body.
            client_id: The MQTT client ID.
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
            self._with_raw_response.test_authorization(
                body,
                client_id=client_id,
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
    def with_raw_response(self) -> TestAuthorizationWithRawResponse:
        return self._with_raw_response


class AsyncTestAuthorization:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTestAuthorizationWithRawResponse(client, server, auth)

    async def test_authorization(
        self,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict,
        *,
        client_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestAuthorizationResponse:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway.

        Requires permission to access the TestAuthorization action.

        Args:
            body: The request body.
            client_id: The MQTT client ID.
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
            await self._with_raw_response.test_authorization(
                body,
                client_id=client_id,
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
    def with_raw_response(self) -> AsyncTestAuthorizationWithRawResponse:
        return self._with_raw_response


class TestAuthorizationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def test_authorization(
        self,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict,
        *,
        client_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway.

        Requires permission to access the TestAuthorization action.

        Args:
            body: The request body.
            client_id: The MQTT client ID.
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
            url_template=self._server.default("/test-authorization"),
            query_params=[param[str | None]("clientId", client_id)],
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
            body=json_body[TestAuthorizationRequest | TestAuthorizationRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[TestAuthorizationResponse],
            error_mapper=test_authorization_error_mapper,
            request_options=request_options,
        )


class AsyncTestAuthorizationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def test_authorization(
        self,
        body: TestAuthorizationRequest | TestAuthorizationRequestDict,
        *,
        client_id: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]:
        """Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to
        test and debug the authorization behavior of devices that connect to the IoT device gateway.

        Requires permission to access the TestAuthorization action.

        Args:
            body: The request body.
            client_id: The MQTT client ID.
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
            url_template=self._server.default("/test-authorization"),
            query_params=[param[str | None]("clientId", client_id)],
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
            body=json_body[TestAuthorizationRequest | TestAuthorizationRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[TestAuthorizationResponse],
            error_mapper=test_authorization_error_mapper,
            request_options=request_options,
        )
