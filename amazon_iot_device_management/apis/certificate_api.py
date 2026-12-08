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
from ..errors.register_certificate_error import RegisterCertificateErrorBody, register_certificate_error_mapper
from ..errors.register_certificate_without_ca_error import (
    RegisterCertificateWithoutCaErrorBody,
    register_certificate_without_ca_error_mapper,
)
from ..models.certificate_register_no_ca_request import (
    CertificateRegisterNoCaRequest,
    CertificateRegisterNoCaRequestDict,
)
from ..models.certificate_register_request import CertificateRegisterRequest, CertificateRegisterRequestDict
from ..models.register_certificate_response import RegisterCertificateResponse
from ..models.register_certificate_without_ca_response import RegisterCertificateWithoutCaResponse
from ..server.server import Server


class CertificateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificateApiWithRawResponse(client, server, auth)

    def register_certificate(
        self,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict,
        *,
        set_as_active: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCertificateResponse:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered.

        Requires permission to access the RegisterCertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the certificate is set to active.</p> <p>Valid values:
                <code>ACTIVE | INACTIVE</code> </p>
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
            ApiError: ResourceAlreadyExistsException InvalidRequestException CertificateValidationException
                CertificateStateException CertificateConflictException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.register_certificate(
                body,
                set_as_active=set_as_active,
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

    def register_certificate_without_ca(
        self,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCertificateWithoutCaResponse:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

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
            ApiError: ResourceAlreadyExistsException InvalidRequestException CertificateStateException
                CertificateValidationException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.register_certificate_without_ca(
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
    def with_raw_response(self) -> CertificateApiWithRawResponse:
        return self._with_raw_response


class AsyncCertificateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificateApiWithRawResponse(client, server, auth)

    async def register_certificate(
        self,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict,
        *,
        set_as_active: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCertificateResponse:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered.

        Requires permission to access the RegisterCertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the certificate is set to active.</p> <p>Valid values:
                <code>ACTIVE | INACTIVE</code> </p>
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
            ApiError: ResourceAlreadyExistsException InvalidRequestException CertificateValidationException
                CertificateStateException CertificateConflictException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.register_certificate(
                body,
                set_as_active=set_as_active,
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

    async def register_certificate_without_ca(
        self,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCertificateWithoutCaResponse:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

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
            ApiError: ResourceAlreadyExistsException InvalidRequestException CertificateStateException
                CertificateValidationException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.register_certificate_without_ca(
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
    def with_raw_response(self) -> AsyncCertificateApiWithRawResponse:
        return self._with_raw_response


class CertificateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def register_certificate(
        self,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict,
        *,
        set_as_active: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered.

        Requires permission to access the RegisterCertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the certificate is set to active.</p> <p>Valid values:
                <code>ACTIVE | INACTIVE</code> </p>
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
            url_template=self._server.default("/certificate/register"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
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
            body=json_body[CertificateRegisterRequest | CertificateRegisterRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    def register_certificate_without_ca(
        self,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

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
            url_template=self._server.default("/certificate/register-no-ca"),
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
            body=json_body[CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[RegisterCertificateWithoutCaResponse],
            error_mapper=register_certificate_without_ca_error_mapper,
            request_options=request_options,
        )


class AsyncCertificateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def register_certificate(
        self,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict,
        *,
        set_as_active: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered.

        Requires permission to access the RegisterCertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the certificate is set to active.</p> <p>Valid values:
                <code>ACTIVE | INACTIVE</code> </p>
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
            url_template=self._server.default("/certificate/register"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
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
            body=json_body[CertificateRegisterRequest | CertificateRegisterRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    async def register_certificate_without_ca(
        self,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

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
            url_template=self._server.default("/certificate/register-no-ca"),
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
            body=json_body[CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[RegisterCertificateWithoutCaResponse],
            error_mapper=register_certificate_without_ca_error_mapper,
            request_options=request_options,
        )
