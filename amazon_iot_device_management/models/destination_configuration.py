from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_url_configuration import HttpUrlConfiguration, HttpUrlConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class DestinationConfiguration(SdkBaseModel):
    """Configuration of the topic rule destination."""

    http_url_configuration: Optional[HttpUrlConfiguration] = Field(default=UNSET, alias="httpUrlConfiguration")
    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="vpcConfiguration")


class DestinationConfigurationDict(TypedDict):
    http_url_configuration: NotRequired[HttpUrlConfigurationDict]
    vpc_configuration: NotRequired[VpcConfigurationDict]
