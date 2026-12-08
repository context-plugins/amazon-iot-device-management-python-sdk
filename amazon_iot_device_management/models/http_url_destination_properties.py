from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpUrlDestinationProperties(SdkBaseModel):
    """HTTP URL destination properties."""

    confirmation_url: Optional[str] = Field(default=UNSET, alias="confirmationUrl")


class HttpUrlDestinationPropertiesDict(TypedDict):
    confirmation_url: NotRequired[str]
