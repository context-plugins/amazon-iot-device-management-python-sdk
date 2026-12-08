from __future__ import annotations

from typing import Any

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
from ..errors.confirm_topic_rule_destination_error import (
    ConfirmTopicRuleDestinationErrorBody,
    confirm_topic_rule_destination_error_mapper,
)
from ..server.server import Server


class Confirmdestination:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfirmdestinationWithRawResponse(client, server, auth)

    def confirm_topic_rule_destination(
        self,
        confirmation_token: str,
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
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint.

        Requires permission to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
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
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ConflictingResourceUpdateException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.confirm_topic_rule_destination(
                confirmation_token,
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
    def with_raw_response(self) -> ConfirmdestinationWithRawResponse:
        return self._with_raw_response


class AsyncConfirmdestination:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfirmdestinationWithRawResponse(client, server, auth)

    async def confirm_topic_rule_destination(
        self,
        confirmation_token: str,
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
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint.

        Requires permission to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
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
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ConflictingResourceUpdateException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.confirm_topic_rule_destination(
                confirmation_token,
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
    def with_raw_response(self) -> AsyncConfirmdestinationWithRawResponse:
        return self._with_raw_response


class ConfirmdestinationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def confirm_topic_rule_destination(
        self,
        confirmation_token: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint.

        Requires permission to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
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
            url_template=self._server.default("/confirmdestination/{confirmationToken}"),
            path_params=[param[str]("confirmationToken", confirmation_token)],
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
            decoder=json_decoder[dict[str, Any]],
            error_mapper=confirm_topic_rule_destination_error_mapper,
            request_options=request_options,
        )


class AsyncConfirmdestinationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def confirm_topic_rule_destination(
        self,
        confirmation_token: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint.

        Requires permission to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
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
            url_template=self._server.default("/confirmdestination/{confirmationToken}"),
            path_params=[param[str]("confirmationToken", confirmation_token)],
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
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=confirm_topic_rule_destination_error_mapper,
            request_options=request_options,
        )
