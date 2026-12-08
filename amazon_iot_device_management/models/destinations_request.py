from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict


class DestinationsRequest(SdkBaseModel):
    destination_configuration: DestinationConfiguration = Field(alias="destinationConfiguration")
    """Configuration of the topic rule destination."""


class DestinationsRequestDict(TypedDict):
    destination_configuration: DestinationConfigurationDict
