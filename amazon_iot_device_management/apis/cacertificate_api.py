from __future__ import annotations

from typing import Any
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
from ..errors.delete_ca_certificate_error import DeleteCaCertificateErrorBody, delete_ca_certificate_error_mapper
from ..errors.describe_ca_certificate_error import DescribeCaCertificateErrorBody, describe_ca_certificate_error_mapper
from ..errors.register_ca_certificate_error import RegisterCaCertificateErrorBody, register_ca_certificate_error_mapper
from ..errors.update_ca_certificate_error import UpdateCaCertificateErrorBody, update_ca_certificate_error_mapper
from ..models.cacertificate_request import CacertificateRequest, CacertificateRequestDict
from ..models.cacertificate_request_register_ca_certificate import (
    CacertificateRequestRegisterCaCertificate,
    CacertificateRequestRegisterCaCertificateDict,
)
from ..models.describe_ca_certificate_response import DescribeCaCertificateResponse
from ..models.enums.auto_registration_status import AutoRegistrationStatusOrStr
from ..models.enums.ca_certificate_status import CaCertificateStatusOrStr
from ..models.register_ca_certificate_response import RegisterCaCertificateResponse
from ..server.server import Server


class CacertificateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacertificateApiWithRawResponse(client, server, auth)

    def delete_ca_certificate(
        self,
        ca_certificate_id: str,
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
        """Deletes a registered CA certificate.

        Requires permission to access the DeleteCACertificate action.

        Args:
            ca_certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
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
            ApiError: InvalidRequestException CertificateStateException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_ca_certificate(
                ca_certificate_id,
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

    def describe_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCaCertificateResponse:
        """Describes a registered CA certificate.

        Requires permission to access the DescribeCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_ca_certificate(
                ca_certificate_id,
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

    def register_ca_certificate(
        self,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCaCertificateResponse:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account.

        Requires permission to access the RegisterCACertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the CA certificate is set to active.</p> <p>Valid
                values: <code>ACTIVE | INACTIVE</code> </p>
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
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
            ApiError: ResourceNotFoundException ResourceAlreadyExistsException RegistrationCodeValidationException
                InvalidRequestException CertificateValidationException ThrottlingException LimitExceededException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.register_ca_certificate(
                body,
                set_as_active=set_as_active,
                allow_auto_registration=allow_auto_registration,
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

    def update_ca_certificate(
        self,
        ca_certificate_id: str,
        body: CacertificateRequest | CacertificateRequestDict,
        *,
        new_status: CaCertificateStatusOrStr | None = None,
        new_auto_registration_status: AutoRegistrationStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a registered CA certificate.

        Requires permission to access the UpdateCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
            body: The request body.
            new_status: <p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value
                REGISTER_INACTIVE is deprecated and should not be used.</p>
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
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
            self._with_raw_response.update_ca_certificate(
                ca_certificate_id,
                body,
                new_status=new_status,
                new_auto_registration_status=new_auto_registration_status,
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
    def with_raw_response(self) -> CacertificateApiWithRawResponse:
        return self._with_raw_response


class AsyncCacertificateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacertificateApiWithRawResponse(client, server, auth)

    async def delete_ca_certificate(
        self,
        ca_certificate_id: str,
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
        """Deletes a registered CA certificate.

        Requires permission to access the DeleteCACertificate action.

        Args:
            ca_certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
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
            ApiError: InvalidRequestException CertificateStateException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ResourceNotFoundException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ca_certificate(
                ca_certificate_id,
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

    async def describe_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCaCertificateResponse:
        """Describes a registered CA certificate.

        Requires permission to access the DescribeCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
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
            ApiError: InvalidRequestException ThrottlingException UnauthorizedException ServiceUnavailableException
                InternalFailureException ResourceNotFoundException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ca_certificate(
                ca_certificate_id,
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

    async def register_ca_certificate(
        self,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCaCertificateResponse:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account.

        Requires permission to access the RegisterCACertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the CA certificate is set to active.</p> <p>Valid
                values: <code>ACTIVE | INACTIVE</code> </p>
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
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
            ApiError: ResourceNotFoundException ResourceAlreadyExistsException RegistrationCodeValidationException
                InvalidRequestException CertificateValidationException ThrottlingException LimitExceededException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.register_ca_certificate(
                body,
                set_as_active=set_as_active,
                allow_auto_registration=allow_auto_registration,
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

    async def update_ca_certificate(
        self,
        ca_certificate_id: str,
        body: CacertificateRequest | CacertificateRequestDict,
        *,
        new_status: CaCertificateStatusOrStr | None = None,
        new_auto_registration_status: AutoRegistrationStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a registered CA certificate.

        Requires permission to access the UpdateCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
            body: The request body.
            new_status: <p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value
                REGISTER_INACTIVE is deprecated and should not be used.</p>
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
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
            await self._with_raw_response.update_ca_certificate(
                ca_certificate_id,
                body,
                new_status=new_status,
                new_auto_registration_status=new_auto_registration_status,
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
    def with_raw_response(self) -> AsyncCacertificateApiWithRawResponse:
        return self._with_raw_response


class CacertificateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteCaCertificateErrorBody]:
        """Deletes a registered CA certificate.

        Requires permission to access the DeleteCACertificate action.

        Args:
            ca_certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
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
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ca_certificate_error_mapper,
            request_options=request_options,
        )

    def describe_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCaCertificateResponse, DescribeCaCertificateErrorBody]:
        """Describes a registered CA certificate.

        Requires permission to access the DescribeCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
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
            decoder=json_decoder[DescribeCaCertificateResponse],
            error_mapper=describe_ca_certificate_error_mapper,
            request_options=request_options,
        )

    def register_ca_certificate(
        self,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCaCertificateResponse, RegisterCaCertificateErrorBody]:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account.

        Requires permission to access the RegisterCACertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the CA certificate is set to active.</p> <p>Valid
                values: <code>ACTIVE | INACTIVE</code> </p>
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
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
            url_template=self._server.default("/cacertificate"),
            query_params=[
                param[bool | None]("setAsActive", set_as_active),
                param[bool | None]("allowAutoRegistration", allow_auto_registration),
            ],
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
            body=json_body[CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict](
                body
            ),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[RegisterCaCertificateResponse],
            error_mapper=register_ca_certificate_error_mapper,
            request_options=request_options,
        )

    def update_ca_certificate(
        self,
        ca_certificate_id: str,
        body: CacertificateRequest | CacertificateRequestDict,
        *,
        new_status: CaCertificateStatusOrStr | None = None,
        new_auto_registration_status: AutoRegistrationStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCaCertificateErrorBody]:
        """Updates a registered CA certificate.

        Requires permission to access the UpdateCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
            body: The request body.
            new_status: <p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value
                REGISTER_INACTIVE is deprecated and should not be used.</p>
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
            query_params=[
                param[CaCertificateStatusOrStr | None]("newStatus", new_status),
                param[AutoRegistrationStatusOrStr | None]("newAutoRegistrationStatus", new_auto_registration_status),
            ],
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
            body=json_body[CacertificateRequest | CacertificateRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=empty_response,
            error_mapper=update_ca_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncCacertificateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteCaCertificateErrorBody]:
        """Deletes a registered CA certificate.

        Requires permission to access the DeleteCACertificate action.

        Args:
            ca_certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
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
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ca_certificate_error_mapper,
            request_options=request_options,
        )

    async def describe_ca_certificate(
        self,
        ca_certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCaCertificateResponse, DescribeCaCertificateErrorBody]:
        """Describes a registered CA certificate.

        Requires permission to access the DescribeCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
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
            decoder=async_json_decoder[DescribeCaCertificateResponse],
            error_mapper=describe_ca_certificate_error_mapper,
            request_options=request_options,
        )

    async def register_ca_certificate(
        self,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCaCertificateResponse, RegisterCaCertificateErrorBody]:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account.

        Requires permission to access the RegisterCACertificate action.

        Args:
            body: The request body.
            set_as_active: <p>A boolean value that specifies if the CA certificate is set to active.</p> <p>Valid
                values: <code>ACTIVE | INACTIVE</code> </p>
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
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
            url_template=self._server.default("/cacertificate"),
            query_params=[
                param[bool | None]("setAsActive", set_as_active),
                param[bool | None]("allowAutoRegistration", allow_auto_registration),
            ],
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
            body=json_body[CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict](
                body
            ),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[RegisterCaCertificateResponse],
            error_mapper=register_ca_certificate_error_mapper,
            request_options=request_options,
        )

    async def update_ca_certificate(
        self,
        ca_certificate_id: str,
        body: CacertificateRequest | CacertificateRequestDict,
        *,
        new_status: CaCertificateStatusOrStr | None = None,
        new_auto_registration_status: AutoRegistrationStatusOrStr | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCaCertificateErrorBody]:
        """Updates a registered CA certificate.

        Requires permission to access the UpdateCACertificate action.

        Args:
            ca_certificate_id: The CA certificate identifier.
            body: The request body.
            new_status: <p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value
                REGISTER_INACTIVE is deprecated and should not be used.</p>
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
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
            url_template=self._server.default("/cacertificate/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
            query_params=[
                param[CaCertificateStatusOrStr | None]("newStatus", new_status),
                param[AutoRegistrationStatusOrStr | None]("newAutoRegistrationStatus", new_auto_registration_status),
            ],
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
            body=json_body[CacertificateRequest | CacertificateRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_empty_response,
            error_mapper=update_ca_certificate_error_mapper,
            request_options=request_options,
        )
