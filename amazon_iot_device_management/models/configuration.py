from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Configuration(SdkBaseModel):
    """Configuration."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")


class ConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
