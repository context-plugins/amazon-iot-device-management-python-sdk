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
from ..errors.transfer_certificate_error import TransferCertificateErrorBody, transfer_certificate_error_mapper
from ..models.transfer_certificate_response import TransferCertificateResponse
from ..models.transfer_certificate_target_aws_account_request import (
    TransferCertificateTargetAwsAccountRequest,
    TransferCertificateTargetAwsAccountRequestDict,
)
from ..server.server import Server


class TransferCertificate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransferCertificateWithRawResponse(client, server, auth)

    def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TransferCertificateResponse:
        """Transfers the specified certificate to the specified Amazon Web Services account.

        Requires permission to access the TransferCertificate action.

        You can cancel the transfer until it is acknowledged by the recipient.

        No notification is sent to the transfer destination's account. It is up to the caller to notify the transfer
        target.

        The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate action to
        deactivate it.

        The certificate must not have any policies attached to it. You can use the DetachPolicy action to detach them.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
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
            ApiError: InvalidRequestException ResourceNotFoundException CertificateStateException
                TransferConflictException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.transfer_certificate(
                certificate_id,
                target_aws_account,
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
    def with_raw_response(self) -> TransferCertificateWithRawResponse:
        return self._with_raw_response


class AsyncTransferCertificate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransferCertificateWithRawResponse(client, server, auth)

    async def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TransferCertificateResponse:
        """Transfers the specified certificate to the specified Amazon Web Services account.

        Requires permission to access the TransferCertificate action.

        You can cancel the transfer until it is acknowledged by the recipient.

        No notification is sent to the transfer destination's account. It is up to the caller to notify the transfer
        target.

        The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate action to
        deactivate it.

        The certificate must not have any policies attached to it. You can use the DetachPolicy action to detach them.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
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
            ApiError: InvalidRequestException ResourceNotFoundException CertificateStateException
                TransferConflictException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.transfer_certificate(
                certificate_id,
                target_aws_account,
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
    def with_raw_response(self) -> AsyncTransferCertificateWithRawResponse:
        return self._with_raw_response


class TransferCertificateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]:
        """Transfers the specified certificate to the specified Amazon Web Services account.

        Requires permission to access the TransferCertificate action.

        You can cancel the transfer until it is acknowledged by the recipient.

        No notification is sent to the transfer destination's account. It is up to the caller to notify the transfer
        target.

        The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate action to
        deactivate it.

        The certificate must not have any policies attached to it. You can use the DetachPolicy action to detach them.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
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
            http_method="PATCH",
            url_template=self._server.default("/transfer-certificate/{certificateId}#targetAwsAccount"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[str]("targetAwsAccount", target_aws_account)],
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
            body=json_body[TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[TransferCertificateResponse],
            error_mapper=transfer_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncTransferCertificateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]:
        """Transfers the specified certificate to the specified Amazon Web Services account.

        Requires permission to access the TransferCertificate action.

        You can cancel the transfer until it is acknowledged by the recipient.

        No notification is sent to the transfer destination's account. It is up to the caller to notify the transfer
        target.

        The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate action to
        deactivate it.

        The certificate must not have any policies attached to it. You can use the DetachPolicy action to detach them.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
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
            http_method="PATCH",
            url_template=self._server.default("/transfer-certificate/{certificateId}#targetAwsAccount"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[str]("targetAwsAccount", target_aws_account)],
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
            body=json_body[TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[TransferCertificateResponse],
            error_mapper=transfer_certificate_error_mapper,
            request_options=request_options,
        )
