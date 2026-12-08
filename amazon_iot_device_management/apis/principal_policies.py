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
    json_decoder,
    param,
    unwrap,
)
from ..errors.attach_principal_policy_error import AttachPrincipalPolicyErrorBody, attach_principal_policy_error_mapper
from ..errors.detach_principal_policy_error import DetachPrincipalPolicyErrorBody, detach_principal_policy_error_mapper
from ..errors.list_principal_policies_error import ListPrincipalPoliciesErrorBody, list_principal_policies_error_mapper
from ..models.list_principal_policies_response import ListPrincipalPoliciesResponse
from ..server.server import Server


class PrincipalPolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PrincipalPoliciesWithRawResponse(client, server, auth)

    def attach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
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
        """Attaches the specified policy to the specified principal (certificate or other credential).

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use AttachPolicy instead.

        Requires permission to access the AttachPrincipalPolicy action.

        Args:
            policy_name: The policy name.
            x_amzn_iot_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            self._with_raw_response.attach_principal_policy(
                policy_name,
                x_amzn_iot_principal,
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

    def detach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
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
        """Removes the specified policy from the specified certificate.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use DetachPolicy instead.

        Requires permission to access the DetachPrincipalPolicy action.

        Args:
            policy_name: The name of the policy to detach.
            x_amzn_iot_principal: <p>The principal.</p> <p>Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).</p>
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
            self._with_raw_response.detach_principal_policy(
                policy_name,
                x_amzn_iot_principal,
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

    def list_principal_policies(
        self,
        x_amzn_iot_principal: str,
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
    ) -> ListPrincipalPoliciesResponse:
        """Lists the policies attached to the specified principal. If you use an Cognito identity, the ID must be in
        AmazonCognito Identity format.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListAttachedPolicies instead.

        Requires permission to access the ListPrincipalPolicies action.

        Args:
            x_amzn_iot_principal: The principal. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, results are returned in ascending creation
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
            self._with_raw_response.list_principal_policies(
                x_amzn_iot_principal,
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
    def with_raw_response(self) -> PrincipalPoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPrincipalPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPrincipalPoliciesWithRawResponse(client, server, auth)

    async def attach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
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
        """Attaches the specified policy to the specified principal (certificate or other credential).

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use AttachPolicy instead.

        Requires permission to access the AttachPrincipalPolicy action.

        Args:
            policy_name: The policy name.
            x_amzn_iot_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            await self._with_raw_response.attach_principal_policy(
                policy_name,
                x_amzn_iot_principal,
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

    async def detach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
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
        """Removes the specified policy from the specified certificate.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use DetachPolicy instead.

        Requires permission to access the DetachPrincipalPolicy action.

        Args:
            policy_name: The name of the policy to detach.
            x_amzn_iot_principal: <p>The principal.</p> <p>Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).</p>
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
            await self._with_raw_response.detach_principal_policy(
                policy_name,
                x_amzn_iot_principal,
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

    async def list_principal_policies(
        self,
        x_amzn_iot_principal: str,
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
    ) -> ListPrincipalPoliciesResponse:
        """Lists the policies attached to the specified principal. If you use an Cognito identity, the ID must be in
        AmazonCognito Identity format.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListAttachedPolicies instead.

        Requires permission to access the ListPrincipalPolicies action.

        Args:
            x_amzn_iot_principal: The principal. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, results are returned in ascending creation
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
            await self._with_raw_response.list_principal_policies(
                x_amzn_iot_principal,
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
    def with_raw_response(self) -> AsyncPrincipalPoliciesWithRawResponse:
        return self._with_raw_response


class PrincipalPoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachPrincipalPolicyErrorBody]:
        """Attaches the specified policy to the specified principal (certificate or other credential).

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use AttachPolicy instead.

        Requires permission to access the AttachPrincipalPolicy action.

        Args:
            policy_name: The policy name.
            x_amzn_iot_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            http_method="PUT",
            url_template=self._server.default("/principal-policies/{policyName}#x-amzn-iot-principal"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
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
            error_mapper=attach_principal_policy_error_mapper,
            request_options=request_options,
        )

    def detach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachPrincipalPolicyErrorBody]:
        """Removes the specified policy from the specified certificate.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use DetachPolicy instead.

        Requires permission to access the DetachPrincipalPolicy action.

        Args:
            policy_name: The name of the policy to detach.
            x_amzn_iot_principal: <p>The principal.</p> <p>Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).</p>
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
            url_template=self._server.default("/principal-policies/{policyName}#x-amzn-iot-principal"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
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
            error_mapper=detach_principal_policy_error_mapper,
            request_options=request_options,
        )

    def list_principal_policies(
        self,
        x_amzn_iot_principal: str,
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
    ) -> ApiResult[ListPrincipalPoliciesResponse, ListPrincipalPoliciesErrorBody]:
        """Lists the policies attached to the specified principal. If you use an Cognito identity, the ID must be in
        AmazonCognito Identity format.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListAttachedPolicies instead.

        Requires permission to access the ListPrincipalPolicies action.

        Args:
            x_amzn_iot_principal: The principal. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, results are returned in ascending creation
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
            url_template=self._server.default("/principal-policies#x-amzn-iot-principal"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListPrincipalPoliciesResponse],
            error_mapper=list_principal_policies_error_mapper,
            request_options=request_options,
        )


class AsyncPrincipalPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachPrincipalPolicyErrorBody]:
        """Attaches the specified policy to the specified principal (certificate or other credential).

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use AttachPolicy instead.

        Requires permission to access the AttachPrincipalPolicy action.

        Args:
            policy_name: The policy name.
            x_amzn_iot_principal: The principal, which can be a certificate ARN (as returned from the CreateCertificate
                operation) or an Amazon Cognito ID.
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
            http_method="PUT",
            url_template=self._server.default("/principal-policies/{policyName}#x-amzn-iot-principal"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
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
            error_mapper=attach_principal_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_principal_policy(
        self,
        policy_name: str,
        x_amzn_iot_principal: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachPrincipalPolicyErrorBody]:
        """Removes the specified policy from the specified certificate.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use DetachPolicy instead.

        Requires permission to access the DetachPrincipalPolicy action.

        Args:
            policy_name: The name of the policy to detach.
            x_amzn_iot_principal: <p>The principal.</p> <p>Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).</p>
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
            url_template=self._server.default("/principal-policies/{policyName}#x-amzn-iot-principal"),
            path_params=[param[str]("policyName", policy_name)],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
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
            error_mapper=detach_principal_policy_error_mapper,
            request_options=request_options,
        )

    async def list_principal_policies(
        self,
        x_amzn_iot_principal: str,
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
    ) -> ApiResult[ListPrincipalPoliciesResponse, ListPrincipalPoliciesErrorBody]:
        """Lists the policies attached to the specified principal. If you use an Cognito identity, the ID must be in
        AmazonCognito Identity format.

        Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements.
        Use ListAttachedPolicies instead.

        Requires permission to access the ListPrincipalPolicies action.

        Args:
            x_amzn_iot_principal: The principal. Valid principals are CertificateArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
                (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId
                (<i>region</i>:<i>id</i>).
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, results are returned in ascending creation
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
            url_template=self._server.default("/principal-policies#x-amzn-iot-principal"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[
                param[str]("x-amzn-iot-principal", x_amzn_iot_principal),
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListPrincipalPoliciesResponse],
            error_mapper=list_principal_policies_error_mapper,
            request_options=request_options,
        )
