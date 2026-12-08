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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_v2_logging_level_error import DeleteV2LoggingLevelErrorBody, delete_v2_logging_level_error_mapper
from ..errors.list_v2_logging_levels_error import ListV2LoggingLevelsErrorBody, list_v2_logging_levels_error_mapper
from ..errors.set_v2_logging_level_error import SetV2LoggingLevelErrorBody, set_v2_logging_level_error_mapper
from ..models.enums.log_target_type import LogTargetTypeOrStr
from ..models.list_v2_logging_levels_response import ListV2LoggingLevelsResponse
from ..models.v2_logging_level_request import V2LoggingLevelRequest, V2LoggingLevelRequestDict
from ..server.server import Server


class V2LoggingLevel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = V2LoggingLevelWithRawResponse(client, server, auth)

    def delete_v2_logging_level(
        self,
        target_type: LogTargetTypeOrStr,
        target_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a logging level.

        Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
            target_name: The name of the resource for which you are configuring logging.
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
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_v2_logging_level(
                target_type,
                target_name,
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

    def list_v2_logging_levels(
        self,
        *,
        target_type: LogTargetTypeOrStr | None = None,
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
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels.

        Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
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
            ApiError: InternalException NotConfiguredException InvalidRequestException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_v2_logging_levels(
                target_type=target_type,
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

    def set_v2_logging_level(
        self,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the logging level.

        Requires permission to access the SetV2LoggingLevel action.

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
            ApiError: InternalException NotConfiguredException InvalidRequestException ServiceUnavailableException
                LimitExceededException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.set_v2_logging_level(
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
    def with_raw_response(self) -> V2LoggingLevelWithRawResponse:
        return self._with_raw_response


class AsyncV2LoggingLevel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncV2LoggingLevelWithRawResponse(client, server, auth)

    async def delete_v2_logging_level(
        self,
        target_type: LogTargetTypeOrStr,
        target_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a logging level.

        Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
            target_name: The name of the resource for which you are configuring logging.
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
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_v2_logging_level(
                target_type,
                target_name,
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

    async def list_v2_logging_levels(
        self,
        *,
        target_type: LogTargetTypeOrStr | None = None,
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
    ) -> ListV2LoggingLevelsResponse:
        """Lists logging levels.

        Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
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
            ApiError: InternalException NotConfiguredException InvalidRequestException ServiceUnavailableException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_v2_logging_levels(
                target_type=target_type,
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

    async def set_v2_logging_level(
        self,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the logging level.

        Requires permission to access the SetV2LoggingLevel action.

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
            ApiError: InternalException NotConfiguredException InvalidRequestException ServiceUnavailableException
                LimitExceededException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.set_v2_logging_level(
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
    def with_raw_response(self) -> AsyncV2LoggingLevelWithRawResponse:
        return self._with_raw_response


class V2LoggingLevelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v2_logging_level(
        self,
        target_type: LogTargetTypeOrStr,
        target_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteV2LoggingLevelErrorBody]:
        """Deletes a logging level.

        Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
            target_name: The name of the resource for which you are configuring logging.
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
            url_template=self._server.default("/v2LoggingLevel#targetType&targetName"),
            query_params=[param[LogTargetTypeOrStr]("targetType", target_type), param[str]("targetName", target_name)],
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
            error_mapper=delete_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    def list_v2_logging_levels(
        self,
        *,
        target_type: LogTargetTypeOrStr | None = None,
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
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]:
        """Lists logging levels.

        Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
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
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[LogTargetTypeOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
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
            decoder=json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels_error_mapper,
            request_options=request_options,
        )

    def set_v2_logging_level(
        self,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetV2LoggingLevelErrorBody]:
        """Sets the logging level.

        Requires permission to access the SetV2LoggingLevel action.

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
            url_template=self._server.default("/v2LoggingLevel"),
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
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=set_v2_logging_level_error_mapper,
            request_options=request_options,
        )


class AsyncV2LoggingLevelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v2_logging_level(
        self,
        target_type: LogTargetTypeOrStr,
        target_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteV2LoggingLevelErrorBody]:
        """Deletes a logging level.

        Requires permission to access the DeleteV2LoggingLevel action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
            target_name: The name of the resource for which you are configuring logging.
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
            url_template=self._server.default("/v2LoggingLevel#targetType&targetName"),
            query_params=[param[LogTargetTypeOrStr]("targetType", target_type), param[str]("targetName", target_name)],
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
            error_mapper=delete_v2_logging_level_error_mapper,
            request_options=request_options,
        )

    async def list_v2_logging_levels(
        self,
        *,
        target_type: LogTargetTypeOrStr | None = None,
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
    ) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]:
        """Lists logging levels.

        Requires permission to access the ListV2LoggingLevels action.

        Args:
            target_type: The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.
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
            url_template=self._server.default("/v2LoggingLevel"),
            query_params=[
                param[LogTargetTypeOrStr | None]("targetType", target_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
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
            decoder=async_json_decoder[ListV2LoggingLevelsResponse],
            error_mapper=list_v2_logging_levels_error_mapper,
            request_options=request_options,
        )

    async def set_v2_logging_level(
        self,
        body: V2LoggingLevelRequest | V2LoggingLevelRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetV2LoggingLevelErrorBody]:
        """Sets the logging level.

        Requires permission to access the SetV2LoggingLevel action.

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
            url_template=self._server.default("/v2LoggingLevel"),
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
            body=json_body[V2LoggingLevelRequest | V2LoggingLevelRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=set_v2_logging_level_error_mapper,
            request_options=request_options,
        )
