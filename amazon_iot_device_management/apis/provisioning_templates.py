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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_provisioning_claim_error import (
    CreateProvisioningClaimErrorBody,
    create_provisioning_claim_error_mapper,
)
from ..errors.create_provisioning_template_error import (
    CreateProvisioningTemplateErrorBody,
    create_provisioning_template_error_mapper,
)
from ..errors.create_provisioning_template_version_error import (
    CreateProvisioningTemplateVersionErrorBody,
    create_provisioning_template_version_error_mapper,
)
from ..errors.delete_provisioning_template_error import (
    DeleteProvisioningTemplateErrorBody,
    delete_provisioning_template_error_mapper,
)
from ..errors.delete_provisioning_template_version_error import (
    DeleteProvisioningTemplateVersionErrorBody,
    delete_provisioning_template_version_error_mapper,
)
from ..errors.describe_provisioning_template_error import (
    DescribeProvisioningTemplateErrorBody,
    describe_provisioning_template_error_mapper,
)
from ..errors.describe_provisioning_template_version_error import (
    DescribeProvisioningTemplateVersionErrorBody,
    describe_provisioning_template_version_error_mapper,
)
from ..errors.list_provisioning_template_versions_error import (
    ListProvisioningTemplateVersionsErrorBody,
    list_provisioning_template_versions_error_mapper,
)
from ..errors.list_provisioning_templates_error import (
    ListProvisioningTemplatesErrorBody,
    list_provisioning_templates_error_mapper,
)
from ..errors.update_provisioning_template_error import (
    UpdateProvisioningTemplateErrorBody,
    update_provisioning_template_error_mapper,
)
from ..models.create_provisioning_claim_response import CreateProvisioningClaimResponse
from ..models.create_provisioning_template_response import CreateProvisioningTemplateResponse
from ..models.create_provisioning_template_version_response import CreateProvisioningTemplateVersionResponse
from ..models.describe_provisioning_template_response import DescribeProvisioningTemplateResponse
from ..models.describe_provisioning_template_version_response import DescribeProvisioningTemplateVersionResponse
from ..models.list_provisioning_template_versions_response import ListProvisioningTemplateVersionsResponse
from ..models.list_provisioning_templates_response import ListProvisioningTemplatesResponse
from ..models.provisioning_templates_request import ProvisioningTemplatesRequest, ProvisioningTemplatesRequestDict
from ..models.provisioning_templates_request_update_provisioning_template import (
    ProvisioningTemplatesRequestUpdateProvisioningTemplate,
    ProvisioningTemplatesRequestUpdateProvisioningTemplateDict,
)
from ..models.provisioning_templates_versions_request import (
    ProvisioningTemplatesVersionsRequest,
    ProvisioningTemplatesVersionsRequestDict,
)
from ..server.server import Server


class ProvisioningTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProvisioningTemplatesWithRawResponse(client, server, auth)

    def create_provisioning_claim(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProvisioningClaimResponse:
        """Creates a provisioning claim.

        Requires permission to access the CreateProvisioningClaim action.

        Args:
            template_name: The name of the provisioning template to use.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_provisioning_claim(
                template_name,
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

    def create_provisioning_template(
        self,
        body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateResponse:
        """Creates a provisioning template.

        Requires permission to access the CreateProvisioningTemplate action.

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
            ApiError: InternalFailureException InvalidRequestException LimitExceededException ThrottlingException
                UnauthorizedException ResourceAlreadyExistsException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_provisioning_template(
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

    def create_provisioning_template_version(
        self,
        template_name: str,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict,
        *,
        set_as_default: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateVersionResponse:
        """Creates a new version of a provisioning template.

        Requires permission to access the CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            body: The request body.
            set_as_default: Sets a fleet provision template version as the default version.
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
            ApiError: VersionsLimitExceededException InternalFailureException InvalidRequestException
                ThrottlingException ResourceNotFoundException UnauthorizedException ConflictingResourceUpdateException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_provisioning_template_version(
                template_name,
                body,
                set_as_default=set_as_default,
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

    def delete_provisioning_template(
        self,
        template_name: str,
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
        """Deletes a provisioning template.

        Requires permission to access the DeleteProvisioningTemplate action.

        Args:
            template_name: The name of the fleet provision template to delete.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException DeleteConflictException
                ThrottlingException ConflictingResourceUpdateException UnauthorizedException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_provisioning_template(
                template_name,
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

    def delete_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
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
        """Deletes a provisioning template version.

        Requires permission to access the DeleteProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ConflictingResourceUpdateException DeleteConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_provisioning_template_version(
                template_name,
                version_id,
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

    def describe_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeProvisioningTemplateResponse:
        """Returns information about a provisioning template.

        Requires permission to access the DescribeProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException ThrottlingException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_provisioning_template(
                template_name,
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

    def describe_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeProvisioningTemplateVersionResponse:
        """Returns information about a provisioning template version.

        Requires permission to access the DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.describe_provisioning_template_version(
                template_name,
                version_id,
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

    def list_provisioning_template_versions(
        self,
        template_name: str,
        *,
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
    ) -> ListProvisioningTemplateVersionsResponse:
        """A list of provisioning template versions.

        Requires permission to access the ListProvisioningTemplateVersions action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_provisioning_template_versions(
                template_name,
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

    def list_provisioning_templates(
        self,
        *,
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
    ) -> ListProvisioningTemplatesResponse:
        """Lists the provisioning templates in your Amazon Web Services account.

        Requires permission to access the ListProvisioningTemplates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException UnauthorizedException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_provisioning_templates(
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

    def update_provisioning_template(
        self,
        template_name: str,
        body: (
            ProvisioningTemplatesRequestUpdateProvisioningTemplate
            | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
        ),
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
        """Updates a provisioning template.

        Requires permission to access the UpdateProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException UnauthorizedException
                ConflictingResourceUpdateException ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_provisioning_template(
                template_name,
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
    def with_raw_response(self) -> ProvisioningTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncProvisioningTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProvisioningTemplatesWithRawResponse(client, server, auth)

    async def create_provisioning_claim(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProvisioningClaimResponse:
        """Creates a provisioning claim.

        Requires permission to access the CreateProvisioningClaim action.

        Args:
            template_name: The name of the provisioning template to use.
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
            ApiError: InvalidRequestException ResourceNotFoundException ThrottlingException UnauthorizedException
                ServiceUnavailableException InternalFailureException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_provisioning_claim(
                template_name,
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

    async def create_provisioning_template(
        self,
        body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateResponse:
        """Creates a provisioning template.

        Requires permission to access the CreateProvisioningTemplate action.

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
            ApiError: InternalFailureException InvalidRequestException LimitExceededException ThrottlingException
                UnauthorizedException ResourceAlreadyExistsException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_provisioning_template(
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

    async def create_provisioning_template_version(
        self,
        template_name: str,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict,
        *,
        set_as_default: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProvisioningTemplateVersionResponse:
        """Creates a new version of a provisioning template.

        Requires permission to access the CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            body: The request body.
            set_as_default: Sets a fleet provision template version as the default version.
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
            ApiError: VersionsLimitExceededException InternalFailureException InvalidRequestException
                ThrottlingException ResourceNotFoundException UnauthorizedException ConflictingResourceUpdateException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_provisioning_template_version(
                template_name,
                body,
                set_as_default=set_as_default,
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

    async def delete_provisioning_template(
        self,
        template_name: str,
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
        """Deletes a provisioning template.

        Requires permission to access the DeleteProvisioningTemplate action.

        Args:
            template_name: The name of the fleet provision template to delete.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException DeleteConflictException
                ThrottlingException ConflictingResourceUpdateException UnauthorizedException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_provisioning_template(
                template_name,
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

    async def delete_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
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
        """Deletes a provisioning template version.

        Requires permission to access the DeleteProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ConflictingResourceUpdateException DeleteConflictException ``error`` is ``Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_provisioning_template_version(
                template_name,
                version_id,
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

    async def describe_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeProvisioningTemplateResponse:
        """Returns information about a provisioning template.

        Requires permission to access the DescribeProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException ThrottlingException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_provisioning_template(
                template_name,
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

    async def describe_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeProvisioningTemplateVersionResponse:
        """Returns information about a provisioning template version.

        Requires permission to access the DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_provisioning_template_version(
                template_name,
                version_id,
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

    async def list_provisioning_template_versions(
        self,
        template_name: str,
        *,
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
    ) -> ListProvisioningTemplateVersionsResponse:
        """A list of provisioning template versions.

        Requires permission to access the ListProvisioningTemplateVersions action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_provisioning_template_versions(
                template_name,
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

    async def list_provisioning_templates(
        self,
        *,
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
    ) -> ListProvisioningTemplatesResponse:
        """Lists the provisioning templates in your Amazon Web Services account.

        Requires permission to access the ListProvisioningTemplates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            ApiError: InternalFailureException InvalidRequestException ThrottlingException UnauthorizedException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_provisioning_templates(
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

    async def update_provisioning_template(
        self,
        template_name: str,
        body: (
            ProvisioningTemplatesRequestUpdateProvisioningTemplate
            | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
        ),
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
        """Updates a provisioning template.

        Requires permission to access the UpdateProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            ApiError: InternalFailureException InvalidRequestException ResourceNotFoundException UnauthorizedException
                ConflictingResourceUpdateException ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_provisioning_template(
                template_name,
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
    def with_raw_response(self) -> AsyncProvisioningTemplatesWithRawResponse:
        return self._with_raw_response


class ProvisioningTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_provisioning_claim(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningClaimResponse, CreateProvisioningClaimErrorBody]:
        """Creates a provisioning claim.

        Requires permission to access the CreateProvisioningClaim action.

        Args:
            template_name: The name of the provisioning template to use.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/provisioning-claim"),
            path_params=[param[str]("templateName", template_name)],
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
            decoder=json_decoder[CreateProvisioningClaimResponse],
            error_mapper=create_provisioning_claim_error_mapper,
            request_options=request_options,
        )

    def create_provisioning_template(
        self,
        body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateResponse, CreateProvisioningTemplateErrorBody]:
        """Creates a provisioning template.

        Requires permission to access the CreateProvisioningTemplate action.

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
            url_template=self._server.default("/provisioning-templates"),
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
            body=json_body[ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateProvisioningTemplateResponse],
            error_mapper=create_provisioning_template_error_mapper,
            request_options=request_options,
        )

    def create_provisioning_template_version(
        self,
        template_name: str,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict,
        *,
        set_as_default: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersionErrorBody]:
        """Creates a new version of a provisioning template.

        Requires permission to access the CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            body: The request body.
            set_as_default: Sets a fleet provision template version as the default version.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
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
            body=json_body[ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[CreateProvisioningTemplateVersionResponse],
            error_mapper=create_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    def delete_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateErrorBody]:
        """Deletes a provisioning template.

        Requires permission to access the DeleteProvisioningTemplate action.

        Args:
            template_name: The name of the fleet provision template to delete.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            error_mapper=delete_provisioning_template_error_mapper,
            request_options=request_options,
        )

    def delete_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateVersionErrorBody]:
        """Deletes a provisioning template version.

        Requires permission to access the DeleteProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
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
            error_mapper=delete_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    def describe_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeProvisioningTemplateResponse, DescribeProvisioningTemplateErrorBody]:
        """Returns information about a provisioning template.

        Requires permission to access the DescribeProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            decoder=json_decoder[DescribeProvisioningTemplateResponse],
            error_mapper=describe_provisioning_template_error_mapper,
            request_options=request_options,
        )

    def describe_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersionErrorBody]:
        """Returns information about a provisioning template version.

        Requires permission to access the DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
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
            decoder=json_decoder[DescribeProvisioningTemplateVersionResponse],
            error_mapper=describe_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    def list_provisioning_template_versions(
        self,
        template_name: str,
        *,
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
    ) -> ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersionsErrorBody]:
        """A list of provisioning template versions.

        Requires permission to access the ListProvisioningTemplateVersions action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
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
            decoder=json_decoder[ListProvisioningTemplateVersionsResponse],
            error_mapper=list_provisioning_template_versions_error_mapper,
            request_options=request_options,
        )

    def list_provisioning_templates(
        self,
        *,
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
    ) -> ApiResult[ListProvisioningTemplatesResponse, ListProvisioningTemplatesErrorBody]:
        """Lists the provisioning templates in your Amazon Web Services account.

        Requires permission to access the ListProvisioningTemplates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            url_template=self._server.default("/provisioning-templates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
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
            decoder=json_decoder[ListProvisioningTemplatesResponse],
            error_mapper=list_provisioning_templates_error_mapper,
            request_options=request_options,
        )

    def update_provisioning_template(
        self,
        template_name: str,
        body: (
            ProvisioningTemplatesRequestUpdateProvisioningTemplate
            | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
        ),
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateProvisioningTemplateErrorBody]:
        """Updates a provisioning template.

        Requires permission to access the UpdateProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            body=json_body[
                (
                    ProvisioningTemplatesRequestUpdateProvisioningTemplate
                    | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
                )
            ](body),
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_provisioning_template_error_mapper,
            request_options=request_options,
        )


class AsyncProvisioningTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_provisioning_claim(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningClaimResponse, CreateProvisioningClaimErrorBody]:
        """Creates a provisioning claim.

        Requires permission to access the CreateProvisioningClaim action.

        Args:
            template_name: The name of the provisioning template to use.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/provisioning-claim"),
            path_params=[param[str]("templateName", template_name)],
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
            decoder=async_json_decoder[CreateProvisioningClaimResponse],
            error_mapper=create_provisioning_claim_error_mapper,
            request_options=request_options,
        )

    async def create_provisioning_template(
        self,
        body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateResponse, CreateProvisioningTemplateErrorBody]:
        """Creates a provisioning template.

        Requires permission to access the CreateProvisioningTemplate action.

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
            url_template=self._server.default("/provisioning-templates"),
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
            body=json_body[ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateProvisioningTemplateResponse],
            error_mapper=create_provisioning_template_error_mapper,
            request_options=request_options,
        )

    async def create_provisioning_template_version(
        self,
        template_name: str,
        body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict,
        *,
        set_as_default: bool | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersionErrorBody]:
        """Creates a new version of a provisioning template.

        Requires permission to access the CreateProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template.
            body: The request body.
            set_as_default: Sets a fleet provision template version as the default version.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[bool | None]("setAsDefault", set_as_default)],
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
            body=json_body[ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[CreateProvisioningTemplateVersionResponse],
            error_mapper=create_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    async def delete_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateErrorBody]:
        """Deletes a provisioning template.

        Requires permission to access the DeleteProvisioningTemplate action.

        Args:
            template_name: The name of the fleet provision template to delete.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            error_mapper=delete_provisioning_template_error_mapper,
            request_options=request_options,
        )

    async def delete_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateVersionErrorBody]:
        """Deletes a provisioning template version.

        Requires permission to access the DeleteProvisioningTemplateVersion action.

        Args:
            template_name: The name of the provisioning template version to delete.
            version_id: The provisioning template version ID to delete.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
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
            error_mapper=delete_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    async def describe_provisioning_template(
        self,
        template_name: str,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeProvisioningTemplateResponse, DescribeProvisioningTemplateErrorBody]:
        """Returns information about a provisioning template.

        Requires permission to access the DescribeProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            decoder=async_json_decoder[DescribeProvisioningTemplateResponse],
            error_mapper=describe_provisioning_template_error_mapper,
            request_options=request_options,
        )

    async def describe_provisioning_template_version(
        self,
        template_name: str,
        version_id: int,
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersionErrorBody]:
        """Returns information about a provisioning template version.

        Requires permission to access the DescribeProvisioningTemplateVersion action.

        Args:
            template_name: The template name.
            version_id: The provisioning template version ID.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions/{versionId}"),
            path_params=[param[str]("templateName", template_name), param[int]("versionId", version_id)],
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
            decoder=async_json_decoder[DescribeProvisioningTemplateVersionResponse],
            error_mapper=describe_provisioning_template_version_error_mapper,
            request_options=request_options,
        )

    async def list_provisioning_template_versions(
        self,
        template_name: str,
        *,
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
    ) -> ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersionsErrorBody]:
        """A list of provisioning template versions.

        Requires permission to access the ListProvisioningTemplateVersions action.

        Args:
            template_name: The name of the provisioning template.
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            url_template=self._server.default("/provisioning-templates/{templateName}/versions"),
            path_params=[param[str]("templateName", template_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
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
            decoder=async_json_decoder[ListProvisioningTemplateVersionsResponse],
            error_mapper=list_provisioning_template_versions_error_mapper,
            request_options=request_options,
        )

    async def list_provisioning_templates(
        self,
        *,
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
    ) -> ApiResult[ListProvisioningTemplatesResponse, ListProvisioningTemplatesErrorBody]:
        """Lists the provisioning templates in your Amazon Web Services account.

        Requires permission to access the ListProvisioningTemplates action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: A token to retrieve the next set of results.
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
            url_template=self._server.default("/provisioning-templates"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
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
            decoder=async_json_decoder[ListProvisioningTemplatesResponse],
            error_mapper=list_provisioning_templates_error_mapper,
            request_options=request_options,
        )

    async def update_provisioning_template(
        self,
        template_name: str,
        body: (
            ProvisioningTemplatesRequestUpdateProvisioningTemplate
            | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
        ),
        *,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateProvisioningTemplateErrorBody]:
        """Updates a provisioning template.

        Requires permission to access the UpdateProvisioningTemplate action.

        Args:
            template_name: The name of the provisioning template.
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
            url_template=self._server.default("/provisioning-templates/{templateName}"),
            path_params=[param[str]("templateName", template_name)],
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
            body=json_body[
                (
                    ProvisioningTemplatesRequestUpdateProvisioningTemplate
                    | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict
                )
            ](body),
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_provisioning_template_error_mapper,
            request_options=request_options,
        )
