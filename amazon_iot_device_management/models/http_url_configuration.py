from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpUrlConfiguration(SdkBaseModel):
    confirmation_url: str = Field(alias="confirmationUrl")


class HttpUrlConfigurationDict(TypedDict):
    confirmation_url: str
