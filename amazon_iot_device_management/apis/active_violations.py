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
from ..errors.list_active_violations_error import ListActiveViolationsErrorBody, list_active_violations_error_mapper
from ..models.enums.behavior_criteria_type import BehaviorCriteriaTypeOrStr
from ..models.enums.verification_state import VerificationStateOrStr
from ..models.list_active_violations_response import ListActiveViolationsResponse
from ..server.server import Server


class ActiveViolations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActiveViolationsWithRawResponse(client, server, auth)

    def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateOrStr | None = None,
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
    ) -> ListActiveViolationsResponse:
        """Lists the active violations for a given Device Defender security profile.

        Requires permission to access the ListActiveViolations action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException InternalFailureException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_active_violations(
                thing_name=thing_name,
                security_profile_name=security_profile_name,
                behavior_criteria_type=behavior_criteria_type,
                list_suppressed_alerts=list_suppressed_alerts,
                verification_state=verification_state,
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
    def with_raw_response(self) -> ActiveViolationsWithRawResponse:
        return self._with_raw_response


class AsyncActiveViolations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActiveViolationsWithRawResponse(client, server, auth)

    async def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateOrStr | None = None,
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
    ) -> ListActiveViolationsResponse:
        """Lists the active violations for a given Device Defender security profile.

        Requires permission to access the ListActiveViolations action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException InternalFailureException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_active_violations(
                thing_name=thing_name,
                security_profile_name=security_profile_name,
                behavior_criteria_type=behavior_criteria_type,
                list_suppressed_alerts=list_suppressed_alerts,
                verification_state=verification_state,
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
    def with_raw_response(self) -> AsyncActiveViolationsWithRawResponse:
        return self._with_raw_response


class ActiveViolationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateOrStr | None = None,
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
    ) -> ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]:
        """Lists the active violations for a given Device Defender security profile.

        Requires permission to access the ListActiveViolations action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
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
            url_template=self._server.default("/active-violations"),
            query_params=[
                param[str | None]("thingName", thing_name),
                param[str | None]("securityProfileName", security_profile_name),
                param[BehaviorCriteriaTypeOrStr | None]("behaviorCriteriaType", behavior_criteria_type),
                param[bool | None]("listSuppressedAlerts", list_suppressed_alerts),
                param[VerificationStateOrStr | None]("verificationState", verification_state),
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
            decoder=json_decoder[ListActiveViolationsResponse],
            error_mapper=list_active_violations_error_mapper,
            request_options=request_options,
        )


class AsyncActiveViolationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_active_violations(
        self,
        *,
        thing_name: str | None = None,
        security_profile_name: str | None = None,
        behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None,
        list_suppressed_alerts: bool | None = None,
        verification_state: VerificationStateOrStr | None = None,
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
    ) -> ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]:
        """Lists the active violations for a given Device Defender security profile.

        Requires permission to access the ListActiveViolations action.

        Args:
            thing_name: The name of the thing whose active violations are listed.
            security_profile_name: The name of the Device Defender security profile for which violations are listed.
            behavior_criteria_type: The criteria for a behavior.
            list_suppressed_alerts: A list of all suppressed alerts.
            verification_state: The verification state of the violation (detect alarm).
            next_token: The token for the next set of results.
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
            url_template=self._server.default("/active-violations"),
            query_params=[
                param[str | None]("thingName", thing_name),
                param[str | None]("securityProfileName", security_profile_name),
                param[BehaviorCriteriaTypeOrStr | None]("behaviorCriteriaType", behavior_criteria_type),
                param[bool | None]("listSuppressedAlerts", list_suppressed_alerts),
                param[VerificationStateOrStr | None]("verificationState", verification_state),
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
            decoder=async_json_decoder[ListActiveViolationsResponse],
            error_mapper=list_active_violations_error_mapper,
            request_options=request_options,
        )
