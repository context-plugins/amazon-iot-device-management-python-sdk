from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_configuration_summary import DomainConfigurationSummary, DomainConfigurationSummaryDict


class ListDomainConfigurationsResponse(SdkBaseModel):
    domain_configurations: Optional[list[DomainConfigurationSummary]] = Field(
        default=UNSET, alias="domainConfigurations"
    )
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListDomainConfigurationsResponseDict(TypedDict):
    domain_configurations: NotRequired[list[DomainConfigurationSummaryDict]]
    next_marker: NotRequired[str]
