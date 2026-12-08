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
    empty_response,
    json_body,
    param,
    unwrap,
)
from ..errors.reject_certificate_transfer_error import (
    RejectCertificateTransferErrorBody,
    reject_certificate_transfer_error_mapper,
)
from ..models.reject_certificate_transfer_request import (
    RejectCertificateTransferRequest,
    RejectCertificateTransferRequestDict,
)
from ..server.server import Server


class RejectCertificateTransfer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RejectCertificateTransferWithRawResponse(client, server, auth)

    def reject_certificate_transfer(
        self,
        certificate_id: str,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict,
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
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE.

        To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

        This operation can only be called by the transfer destination. After it is called, the certificate will be
        returned to the source's account in the INACTIVE state.

        Requires permission to access the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            ApiError: ResourceNotFoundException TransferAlreadyCompletedException InvalidRequestException
                ThrottlingException UnauthorizedException ServiceUnavailableException InternalFailureException ``error``
                is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.reject_certificate_transfer(
                certificate_id,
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
    def with_raw_response(self) -> RejectCertificateTransferWithRawResponse:
        return self._with_raw_response


class AsyncRejectCertificateTransfer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRejectCertificateTransferWithRawResponse(client, server, auth)

    async def reject_certificate_transfer(
        self,
        certificate_id: str,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict,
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
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE.

        To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

        This operation can only be called by the transfer destination. After it is called, the certificate will be
        returned to the source's account in the INACTIVE state.

        Requires permission to access the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            ApiError: ResourceNotFoundException TransferAlreadyCompletedException InvalidRequestException
                ThrottlingException UnauthorizedException ServiceUnavailableException InternalFailureException ``error``
                is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.reject_certificate_transfer(
                certificate_id,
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
    def with_raw_response(self) -> AsyncRejectCertificateTransferWithRawResponse:
        return self._with_raw_response


class RejectCertificateTransferWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def reject_certificate_transfer(
        self,
        certificate_id: str,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectCertificateTransferErrorBody]:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE.

        To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

        This operation can only be called by the transfer destination. After it is called, the certificate will be
        returned to the source's account in the INACTIVE state.

        Requires permission to access the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            url_template=self._server.default("/reject-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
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
            body=json_body[RejectCertificateTransferRequest | RejectCertificateTransferRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=reject_certificate_transfer_error_mapper,
            request_options=request_options,
        )


class AsyncRejectCertificateTransferWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def reject_certificate_transfer(
        self,
        certificate_id: str,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectCertificateTransferErrorBody]:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE.

        To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

        This operation can only be called by the transfer destination. After it is called, the certificate will be
        returned to the source's account in the INACTIVE state.

        Requires permission to access the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            url_template=self._server.default("/reject-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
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
            body=json_body[RejectCertificateTransferRequest | RejectCertificateTransferRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=reject_certificate_transfer_error_mapper,
            request_options=request_options,
        )
