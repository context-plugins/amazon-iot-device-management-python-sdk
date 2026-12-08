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
from ..errors.get_behavior_model_training_summaries_error import (
    GetBehaviorModelTrainingSummariesErrorBody,
    get_behavior_model_training_summaries_error_mapper,
)
from ..models.get_behavior_model_training_summaries_response import GetBehaviorModelTrainingSummariesResponse
from ..server.server import Server


class BehaviorModelTraining:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BehaviorModelTrainingWithRawResponse(client, server, auth)

    def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBehaviorModelTrainingSummariesResponse:
        """Returns a Device Defender's ML Detect Security Profile training model's status.

        Requires permission to access the GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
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
            self._with_raw_response.get_behavior_model_training_summaries(
                security_profile_name=security_profile_name,
                max_results=max_results,
                next_token=next_token,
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
    def with_raw_response(self) -> BehaviorModelTrainingWithRawResponse:
        return self._with_raw_response


class AsyncBehaviorModelTraining:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBehaviorModelTrainingWithRawResponse(client, server, auth)

    async def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBehaviorModelTrainingSummariesResponse:
        """Returns a Device Defender's ML Detect Security Profile training model's status.

        Requires permission to access the GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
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
            await self._with_raw_response.get_behavior_model_training_summaries(
                security_profile_name=security_profile_name,
                max_results=max_results,
                next_token=next_token,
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
    def with_raw_response(self) -> AsyncBehaviorModelTrainingWithRawResponse:
        return self._with_raw_response


class BehaviorModelTrainingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]:
        """Returns a Device Defender's ML Detect Security Profile training model's status.

        Requires permission to access the GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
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
            url_template=self._server.default("/behavior-model-training/summaries"),
            query_params=[
                param[str | None]("securityProfileName", security_profile_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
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
            decoder=json_decoder[GetBehaviorModelTrainingSummariesResponse],
            error_mapper=get_behavior_model_training_summaries_error_mapper,
            request_options=request_options,
        )


class AsyncBehaviorModelTrainingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_behavior_model_training_summaries(
        self,
        *,
        security_profile_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]:
        """Returns a Device Defender's ML Detect Security Profile training model's status.

        Requires permission to access the GetBehaviorModelTrainingSummaries action.

        Args:
            security_profile_name: The name of the security profile.
            max_results: The maximum number of results to return at one time. The default is 10.
            next_token: The token for the next set of results.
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
            url_template=self._server.default("/behavior-model-training/summaries"),
            query_params=[
                param[str | None]("securityProfileName", security_profile_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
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
            decoder=async_json_decoder[GetBehaviorModelTrainingSummariesResponse],
            error_mapper=get_behavior_model_training_summaries_error_mapper,
            request_options=request_options,
        )
