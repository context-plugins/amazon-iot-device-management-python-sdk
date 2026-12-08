from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_config import AuthorizerConfig, AuthorizerConfigDict
from .enums.domain_configuration_status_domain_configurations_request import (
    DomainConfigurationStatusDomainConfigurationsRequestOrStr,
)


class DomainConfigurationsRequestUpdateDomainConfiguration(SdkBaseModel):
    authorizer_config: Optional[AuthorizerConfig] = Field(default=UNSET, alias="authorizerConfig")
    """An object that specifies the authorization service for a domain."""

    domain_configuration_status: Optional[DomainConfigurationStatusDomainConfigurationsRequestOrStr] = Field(
        default=UNSET, alias="domainConfigurationStatus"
    )
    """The status to which the domain configuration should be updated."""

    remove_authorizer_config: Optional[bool] = Field(default=UNSET, alias="removeAuthorizerConfig")
    """Removes the authorization configuration from a domain."""


class DomainConfigurationsRequestUpdateDomainConfigurationDict(TypedDict):
    authorizer_config: NotRequired[AuthorizerConfigDict]
    domain_configuration_status: NotRequired[DomainConfigurationStatusDomainConfigurationsRequestOrStr]
    remove_authorizer_config: NotRequired[bool]
