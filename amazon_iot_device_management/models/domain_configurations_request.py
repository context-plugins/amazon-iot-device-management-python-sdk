from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_config import AuthorizerConfig, AuthorizerConfigDict
from .enums.service_type_domain_configurations_request import ServiceTypeDomainConfigurationsRequestOrStr
from .tag_model import TagModel, TagModelDict


class DomainConfigurationsRequest(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain."""

    server_certificate_arns: Optional[list[str]] = Field(default=UNSET, alias="serverCertificateArns")
    """The ARNs of the certificates that IoT passes to the device during the TLS handshake. Currently you can specify
    only one certificate ARN. This value is not required for Amazon Web Services-managed domains."""

    validation_certificate_arn: Optional[str] = Field(default=UNSET, alias="validationCertificateArn")
    """The certificate used to validate the server certificate and prove domain name ownership. This certificate must be
    signed by a public certificate authority. This value is not required for Amazon Web Services-managed domains."""

    authorizer_config: Optional[AuthorizerConfig] = Field(default=UNSET, alias="authorizerConfig")
    """An object that specifies the authorization service for a domain."""

    service_type: Optional[ServiceTypeDomainConfigurationsRequestOrStr] = Field(default=UNSET, alias="serviceType")
    """<p>The type of service delivered by the endpoint.</p> <note> <p>Amazon Web Services IoT Core currently supports
    only the <code>DATA</code> service type.</p> </note>"""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the domain configuration.</p> <note> <p>For URI Request parameters use
    format: ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""


class DomainConfigurationsRequestDict(TypedDict):
    domain_name: NotRequired[str]
    server_certificate_arns: NotRequired[list[str]]
    validation_certificate_arn: NotRequired[str]
    authorizer_config: NotRequired[AuthorizerConfigDict]
    service_type: NotRequired[ServiceTypeDomainConfigurationsRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
