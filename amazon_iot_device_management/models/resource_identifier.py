from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .issuer_certificate_identifier_resource_identifier import (
    IssuerCertificateIdentifierResourceIdentifier,
    IssuerCertificateIdentifierResourceIdentifierDict,
)
from .policy_version_identifier_resource_identifier import (
    PolicyVersionIdentifierResourceIdentifier,
    PolicyVersionIdentifierResourceIdentifierDict,
)


class ResourceIdentifier(SdkBaseModel):
    """Information that identifies the noncompliant resource."""

    device_certificate_id: Optional[str] = Field(default=UNSET, alias="deviceCertificateId")
    ca_certificate_id: Optional[str] = Field(default=UNSET, alias="caCertificateId")
    cognito_identity_pool_id: Optional[str] = Field(default=UNSET, alias="cognitoIdentityPoolId")
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    policy_version_identifier: Optional[PolicyVersionIdentifierResourceIdentifier] = Field(
        default=UNSET, alias="policyVersionIdentifier"
    )
    account: Optional[str] = UNSET
    iam_role_arn: Optional[str] = Field(default=UNSET, alias="iamRoleArn")
    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")
    issuer_certificate_identifier: Optional[IssuerCertificateIdentifierResourceIdentifier] = Field(
        default=UNSET, alias="issuerCertificateIdentifier"
    )
    device_certificate_arn: Optional[str] = Field(default=UNSET, alias="deviceCertificateArn")


class ResourceIdentifierDict(TypedDict):
    device_certificate_id: NotRequired[str]
    ca_certificate_id: NotRequired[str]
    cognito_identity_pool_id: NotRequired[str]
    client_id: NotRequired[str]
    policy_version_identifier: NotRequired[PolicyVersionIdentifierResourceIdentifierDict]
    account: NotRequired[str]
    iam_role_arn: NotRequired[str]
    role_alias_arn: NotRequired[str]
    issuer_certificate_identifier: NotRequired[IssuerCertificateIdentifierResourceIdentifierDict]
    device_certificate_arn: NotRequired[str]
