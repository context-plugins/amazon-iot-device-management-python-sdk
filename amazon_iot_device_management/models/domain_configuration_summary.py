from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_type_variant_jfilnd import ServiceTypeVariantJfilndOrStr


class DomainConfigurationSummary(SdkBaseModel):
    """<p>The summary of a domain configuration. A domain configuration specifies custom IoT-specific information about
    a domain. A domain configuration can be associated with an Amazon Web Services-managed domain (for example,
    dbc123defghijk.iot.us-west-2.amazonaws.com), a customer managed domain, or a default endpoint.</p> <ul> <li>
    <p>Data</p> </li> <li> <p>Jobs</p> </li> <li> <p>CredentialProvider</p> </li> </ul>"""

    domain_configuration_name: Optional[str] = Field(default=UNSET, alias="domainConfigurationName")
    domain_configuration_arn: Optional[str] = Field(default=UNSET, alias="domainConfigurationArn")
    service_type: Optional[ServiceTypeVariantJfilndOrStr] = Field(default=UNSET, alias="serviceType")


class DomainConfigurationSummaryDict(TypedDict):
    domain_configuration_name: NotRequired[str]
    domain_configuration_arn: NotRequired[str]
    service_type: NotRequired[ServiceTypeVariantJfilndOrStr]
