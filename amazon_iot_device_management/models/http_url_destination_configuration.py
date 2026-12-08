from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpUrlDestinationConfiguration(SdkBaseModel):
    """HTTP URL destination configuration used by the topic rule's HTTP action."""

    confirmation_url: str = Field(alias="confirmationUrl")


class HttpUrlDestinationConfigurationDict(TypedDict):
    confirmation_url: str
