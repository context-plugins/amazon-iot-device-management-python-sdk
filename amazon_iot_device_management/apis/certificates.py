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
from ..errors.create_certificate_from_csr_error import (
    CreateCertificateFromCsrErrorBody,
    create_certificate_from_csr_error_mapper,
)
from ..errors.delete_certificate_error import DeleteCertificateErrorBody, delete_certificate_error_mapper
from ..errors.describe_certificate_error import DescribeCertificateErrorBody, describe_certificate_error_mapper
from ..errors.list_certificates_error import ListCertificatesErrorBody, list_certificates_error_mapper
from ..errors.update_certificate_error import UpdateCertificateErrorBody, update_certificate_error_mapper
from ..models.certificates_request import CertificatesRequest, CertificatesRequestDict
from ..models.create_certificate_from_csr_response import CreateCertificateFromCsrResponse
from ..models.describe_certificate_response import DescribeCertificateResponse
from ..models.enums.certificate_status import CertificateStatusOrStr
from ..models.list_certificates_response import ListCertificatesResponse
from ..server.server import Server


class Certificates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificatesWithRawResponse(client, server, auth)

    def create_certificate_from_csr(
        self,
        body: CertificatesRequest | CertificatesRequestDict,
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
    ) -> CreateCertificateFromCsrResponse:
        """Creates an X.509 certificate using the specified certificate signing request.

        Requires permission to access the CreateCertificateFromCsr action.

        The CSR must include a public key that is either an RSA key with a length of at least 2048 bits or an ECC key
        from NIST P-25 or NIST P-384 curves. For supported certificates, consult Certificate signing algorithms
        supported by IoT.

        Reusing the same certificate signing request (CSR) results in a distinct certificate.

        You can create multiple certificates in a batch by creating a directory, copying multiple .csr files into that
        directory, and then specifying that directory on the command line. The following commands show how to create a
        batch of certificates given a batch of CSRs. In the following commands, we assume that a set of CSRs are located
        inside of the directory my-csr-directory:

        On Linux and OS X, the command is:

        $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        This command lists all of the CSRs in my-csr-directory and pipes each CSR file name to the aws iot
        create-certificate-from-csr Amazon Web Services CLI command to create a certificate for the corresponding CSR.

        You can also run the aws iot create-certificate-from-csr part of the command in parallel to speed up the
        certificate creation process:

        $ ls my-csr-directory/ | xargs -P 10 -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        On Windows PowerShell, the command to create certificates for all CSRs in my-csr-directory is:

        > ls -Name my-csr-directory | %{aws iot create-certificate-from-csr --certificate-signing-request
            file://my-csr-directory/$_}

        On a Windows command prompt, the command to create certificates for all CSRs in my-csr-directory is:

        > forfiles /p my-csr-directory /c "cmd /c aws iot create-certificate-from-csr --certificate-signing-request
            file://@path"

        Args:
            body: The request body.
            set_as_active: Specifies whether the certificate is active.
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
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_certificate_from_csr(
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

    def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified certificate.

        A certificate cannot be deleted if it has a policy or IoT thing attached to it or if its status is set to
        ACTIVE. To delete a certificate, first use the DetachPolicy action to detach all policies. Next, use the
        UpdateCertificate action to set the certificate to the INACTIVE status.

        Requires permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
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
            ApiError: CertificateStateException DeleteConflictException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_certificate(
                certificate_id,
                force_delete=force_delete,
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

    def describe_certificate(
        self,
        certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeCertificateResponse:
        """Gets information about the specified certificate.

        Requires permission to access the DescribeCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            self._with_raw_response.describe_certificate(
                certificate_id,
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

    def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCertificatesResponse:
        """Lists the certificates registered in your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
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
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_certificates(
                page_size=page_size,
                marker=marker,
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

    def update_certificate(
        self,
        certificate_id: str,
        new_status: CertificateStatusOrStr,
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
        """Updates the status of the specified certificate. This operation is idempotent.

        Requires permission to access the UpdateCertificate action.

        Certificates must be in the ACTIVE state to authenticate devices that use a certificate to connect to IoT.

        Within a few minutes of updating a certificate from the ACTIVE state to any other state, IoT disconnects all
        devices that used that certificate to connect. Devices cannot use a certificate that is not in the ACTIVE state
        to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: <p>The new status.</p> <p> <b>Note:</b> Setting the status to PENDING_TRANSFER or
                PENDING_ACTIVATION will result in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are
                statuses used internally by IoT. They are not intended for developer use.</p> <p> <b>Note:</b> The
                status value REGISTER_INACTIVE is deprecated and should not be used.</p>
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
            ApiError: ResourceNotFoundException CertificateStateException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_certificate(
                certificate_id,
                new_status,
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
    def with_raw_response(self) -> CertificatesWithRawResponse:
        return self._with_raw_response


class AsyncCertificates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificatesWithRawResponse(client, server, auth)

    async def create_certificate_from_csr(
        self,
        body: CertificatesRequest | CertificatesRequestDict,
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
    ) -> CreateCertificateFromCsrResponse:
        """Creates an X.509 certificate using the specified certificate signing request.

        Requires permission to access the CreateCertificateFromCsr action.

        The CSR must include a public key that is either an RSA key with a length of at least 2048 bits or an ECC key
        from NIST P-25 or NIST P-384 curves. For supported certificates, consult Certificate signing algorithms
        supported by IoT.

        Reusing the same certificate signing request (CSR) results in a distinct certificate.

        You can create multiple certificates in a batch by creating a directory, copying multiple .csr files into that
        directory, and then specifying that directory on the command line. The following commands show how to create a
        batch of certificates given a batch of CSRs. In the following commands, we assume that a set of CSRs are located
        inside of the directory my-csr-directory:

        On Linux and OS X, the command is:

        $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        This command lists all of the CSRs in my-csr-directory and pipes each CSR file name to the aws iot
        create-certificate-from-csr Amazon Web Services CLI command to create a certificate for the corresponding CSR.

        You can also run the aws iot create-certificate-from-csr part of the command in parallel to speed up the
        certificate creation process:

        $ ls my-csr-directory/ | xargs -P 10 -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        On Windows PowerShell, the command to create certificates for all CSRs in my-csr-directory is:

        > ls -Name my-csr-directory | %{aws iot create-certificate-from-csr --certificate-signing-request
            file://my-csr-directory/$_}

        On a Windows command prompt, the command to create certificates for all CSRs in my-csr-directory is:

        > forfiles /p my-csr-directory /c "cmd /c aws iot create-certificate-from-csr --certificate-signing-request
            file://@path"

        Args:
            body: The request body.
            set_as_active: Specifies whether the certificate is active.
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
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_certificate_from_csr(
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

    async def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified certificate.

        A certificate cannot be deleted if it has a policy or IoT thing attached to it or if its status is set to
        ACTIVE. To delete a certificate, first use the DetachPolicy action to detach all policies. Next, use the
        UpdateCertificate action to set the certificate to the INACTIVE status.

        Requires permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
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
            ApiError: CertificateStateException DeleteConflictException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_certificate(
                certificate_id,
                force_delete=force_delete,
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

    async def describe_certificate(
        self,
        certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeCertificateResponse:
        """Gets information about the specified certificate.

        Requires permission to access the DescribeCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            await self._with_raw_response.describe_certificate(
                certificate_id,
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

    async def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCertificatesResponse:
        """Lists the certificates registered in your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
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
                InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_certificates(
                page_size=page_size,
                marker=marker,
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

    async def update_certificate(
        self,
        certificate_id: str,
        new_status: CertificateStatusOrStr,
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
        """Updates the status of the specified certificate. This operation is idempotent.

        Requires permission to access the UpdateCertificate action.

        Certificates must be in the ACTIVE state to authenticate devices that use a certificate to connect to IoT.

        Within a few minutes of updating a certificate from the ACTIVE state to any other state, IoT disconnects all
        devices that used that certificate to connect. Devices cannot use a certificate that is not in the ACTIVE state
        to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: <p>The new status.</p> <p> <b>Note:</b> Setting the status to PENDING_TRANSFER or
                PENDING_ACTIVATION will result in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are
                statuses used internally by IoT. They are not intended for developer use.</p> <p> <b>Note:</b> The
                status value REGISTER_INACTIVE is deprecated and should not be used.</p>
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
            ApiError: ResourceNotFoundException CertificateStateException InvalidRequestException ThrottlingException
                UnauthorizedException ServiceUnavailableException InternalFailureException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_certificate(
                certificate_id,
                new_status,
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
    def with_raw_response(self) -> AsyncCertificatesWithRawResponse:
        return self._with_raw_response


class CertificatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_certificate_from_csr(
        self,
        body: CertificatesRequest | CertificatesRequestDict,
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
    ) -> ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]:
        """Creates an X.509 certificate using the specified certificate signing request.

        Requires permission to access the CreateCertificateFromCsr action.

        The CSR must include a public key that is either an RSA key with a length of at least 2048 bits or an ECC key
        from NIST P-25 or NIST P-384 curves. For supported certificates, consult Certificate signing algorithms
        supported by IoT.

        Reusing the same certificate signing request (CSR) results in a distinct certificate.

        You can create multiple certificates in a batch by creating a directory, copying multiple .csr files into that
        directory, and then specifying that directory on the command line. The following commands show how to create a
        batch of certificates given a batch of CSRs. In the following commands, we assume that a set of CSRs are located
        inside of the directory my-csr-directory:

        On Linux and OS X, the command is:

        $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        This command lists all of the CSRs in my-csr-directory and pipes each CSR file name to the aws iot
        create-certificate-from-csr Amazon Web Services CLI command to create a certificate for the corresponding CSR.

        You can also run the aws iot create-certificate-from-csr part of the command in parallel to speed up the
        certificate creation process:

        $ ls my-csr-directory/ | xargs -P 10 -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        On Windows PowerShell, the command to create certificates for all CSRs in my-csr-directory is:

        > ls -Name my-csr-directory | %{aws iot create-certificate-from-csr --certificate-signing-request
            file://my-csr-directory/$_}

        On a Windows command prompt, the command to create certificates for all CSRs in my-csr-directory is:

        > forfiles /p my-csr-directory /c "cmd /c aws iot create-certificate-from-csr --certificate-signing-request
            file://@path"

        Args:
            body: The request body.
            set_as_active: Specifies whether the certificate is active.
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
            url_template=self._server.default("/certificates"),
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
            body=json_body[CertificatesRequest | CertificatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateCertificateFromCsrResponse],
            error_mapper=create_certificate_from_csr_error_mapper,
            request_options=request_options,
        )

    def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes the specified certificate.

        A certificate cannot be deleted if it has a policy or IoT thing attached to it or if its status is set to
        ACTIVE. To delete a certificate, first use the DetachPolicy action to detach all policies. Next, use the
        UpdateCertificate action to set the certificate to the INACTIVE status.

        Requires permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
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
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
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
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    def describe_certificate(
        self,
        certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]:
        """Gets information about the specified certificate.

        Requires permission to access the DescribeCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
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
            decoder=json_decoder[DescribeCertificateResponse],
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]:
        """Lists the certificates registered in your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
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
            url_template=self._server.default("/certificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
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
            decoder=json_decoder[ListCertificatesResponse],
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    def update_certificate(
        self,
        certificate_id: str,
        new_status: CertificateStatusOrStr,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCertificateErrorBody]:
        """Updates the status of the specified certificate. This operation is idempotent.

        Requires permission to access the UpdateCertificate action.

        Certificates must be in the ACTIVE state to authenticate devices that use a certificate to connect to IoT.

        Within a few minutes of updating a certificate from the ACTIVE state to any other state, IoT disconnects all
        devices that used that certificate to connect. Devices cannot use a certificate that is not in the ACTIVE state
        to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: <p>The new status.</p> <p> <b>Note:</b> Setting the status to PENDING_TRANSFER or
                PENDING_ACTIVATION will result in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are
                statuses used internally by IoT. They are not intended for developer use.</p> <p> <b>Note:</b> The
                status value REGISTER_INACTIVE is deprecated and should not be used.</p>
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
            url_template=self._server.default("/certificates/{certificateId}#newStatus"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[CertificateStatusOrStr]("newStatus", new_status)],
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
            error_mapper=update_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncCertificatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_certificate_from_csr(
        self,
        body: CertificatesRequest | CertificatesRequestDict,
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
    ) -> ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]:
        """Creates an X.509 certificate using the specified certificate signing request.

        Requires permission to access the CreateCertificateFromCsr action.

        The CSR must include a public key that is either an RSA key with a length of at least 2048 bits or an ECC key
        from NIST P-25 or NIST P-384 curves. For supported certificates, consult Certificate signing algorithms
        supported by IoT.

        Reusing the same certificate signing request (CSR) results in a distinct certificate.

        You can create multiple certificates in a batch by creating a directory, copying multiple .csr files into that
        directory, and then specifying that directory on the command line. The following commands show how to create a
        batch of certificates given a batch of CSRs. In the following commands, we assume that a set of CSRs are located
        inside of the directory my-csr-directory:

        On Linux and OS X, the command is:

        $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        This command lists all of the CSRs in my-csr-directory and pipes each CSR file name to the aws iot
        create-certificate-from-csr Amazon Web Services CLI command to create a certificate for the corresponding CSR.

        You can also run the aws iot create-certificate-from-csr part of the command in parallel to speed up the
        certificate creation process:

        $ ls my-csr-directory/ | xargs -P 10 -I {} aws iot create-certificate-from-csr --certificate-signing-request
        file://my-csr-directory/{}

        On Windows PowerShell, the command to create certificates for all CSRs in my-csr-directory is:

        > ls -Name my-csr-directory | %{aws iot create-certificate-from-csr --certificate-signing-request
            file://my-csr-directory/$_}

        On a Windows command prompt, the command to create certificates for all CSRs in my-csr-directory is:

        > forfiles /p my-csr-directory /c "cmd /c aws iot create-certificate-from-csr --certificate-signing-request
            file://@path"

        Args:
            body: The request body.
            set_as_active: Specifies whether the certificate is active.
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
            url_template=self._server.default("/certificates"),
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
            body=json_body[CertificatesRequest | CertificatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateCertificateFromCsrResponse],
            error_mapper=create_certificate_from_csr_error_mapper,
            request_options=request_options,
        )

    async def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCertificateErrorBody]:
        """Deletes the specified certificate.

        A certificate cannot be deleted if it has a policy or IoT thing attached to it or if its status is set to
        ACTIVE. To delete a certificate, first use the DetachPolicy action to detach all policies. Next, use the
        UpdateCertificate action to set the certificate to the INACTIVE status.

        Requires permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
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
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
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
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    async def describe_certificate(
        self,
        certificate_id: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]:
        """Gets information about the specified certificate.

        Requires permission to access the DescribeCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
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
            decoder=async_json_decoder[DescribeCertificateResponse],
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    async def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]:
        """Lists the certificates registered in your Amazon Web Services account.

        The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional
        results.

        Requires permission to access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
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
            url_template=self._server.default("/certificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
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
            decoder=async_json_decoder[ListCertificatesResponse],
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    async def update_certificate(
        self,
        certificate_id: str,
        new_status: CertificateStatusOrStr,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCertificateErrorBody]:
        """Updates the status of the specified certificate. This operation is idempotent.

        Requires permission to access the UpdateCertificate action.

        Certificates must be in the ACTIVE state to authenticate devices that use a certificate to connect to IoT.

        Within a few minutes of updating a certificate from the ACTIVE state to any other state, IoT disconnects all
        devices that used that certificate to connect. Devices cannot use a certificate that is not in the ACTIVE state
        to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: <p>The new status.</p> <p> <b>Note:</b> Setting the status to PENDING_TRANSFER or
                PENDING_ACTIVATION will result in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are
                statuses used internally by IoT. They are not intended for developer use.</p> <p> <b>Note:</b> The
                status value REGISTER_INACTIVE is deprecated and should not be used.</p>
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
            url_template=self._server.default("/certificates/{certificateId}#newStatus"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[CertificateStatusOrStr]("newStatus", new_status)],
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
            error_mapper=update_certificate_error_mapper,
            request_options=request_options,
        )
