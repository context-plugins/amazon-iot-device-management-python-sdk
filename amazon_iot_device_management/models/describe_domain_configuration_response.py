from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_config_describe_domain_configuration_response import (
    AuthorizerConfigDescribeDomainConfigurationResponse,
    AuthorizerConfigDescribeDomainConfigurationResponseDict,
)
from .enums.domain_configuration_status_describe_domain_configuration_response import (
    DomainConfigurationStatusDescribeDomainConfigurationResponseOrStr,
)
from .enums.domain_type_describe_domain_configuration_response import DomainTypeDescribeDomainConfigurationResponseOrStr
from .enums.service_type_variant_jfilnd import ServiceTypeVariantJfilndOrStr
from .server_certificate_summary import ServerCertificateSummary, ServerCertificateSummaryDict


class DescribeDomainConfigurationResponse(SdkBaseModel):
    domain_configuration_name: Optional[str] = Field(default=UNSET, alias="domainConfigurationName")
    domain_configuration_arn: Optional[str] = Field(default=UNSET, alias="domainConfigurationArn")
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    server_certificates: Optional[list[ServerCertificateSummary]] = Field(default=UNSET, alias="serverCertificates")
    authorizer_config: Optional[AuthorizerConfigDescribeDomainConfigurationResponse] = Field(
        default=UNSET, alias="authorizerConfig"
    )
    domain_configuration_status: Optional[DomainConfigurationStatusDescribeDomainConfigurationResponseOrStr] = Field(
        default=UNSET, alias="domainConfigurationStatus"
    )
    service_type: Optional[ServiceTypeVariantJfilndOrStr] = Field(default=UNSET, alias="serviceType")
    domain_type: Optional[DomainTypeDescribeDomainConfigurationResponseOrStr] = Field(default=UNSET, alias="domainType")
    last_status_change_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChangeDate")


class DescribeDomainConfigurationResponseDict(TypedDict):
    domain_configuration_name: NotRequired[str]
    domain_configuration_arn: NotRequired[str]
    domain_name: NotRequired[str]
    server_certificates: NotRequired[list[ServerCertificateSummaryDict]]
    authorizer_config: NotRequired[AuthorizerConfigDescribeDomainConfigurationResponseDict]
    domain_configuration_status: NotRequired[DomainConfigurationStatusDescribeDomainConfigurationResponseOrStr]
    service_type: NotRequired[ServiceTypeVariantJfilndOrStr]
    domain_type: NotRequired[DomainTypeDescribeDomainConfigurationResponseOrStr]
    last_status_change_date: NotRequired[RFC3339DateTime]
