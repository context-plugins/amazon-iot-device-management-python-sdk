from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkTypedExtrasModel
from .configuration import Configuration, ConfigurationDict


class EventConfigurations(SdkTypedExtrasModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    __pydantic_extra__: dict[str, Configuration] = Field(init=False)


class EventConfigurationsDict(TypedDict, extra_items=ConfigurationDict):  # type: ignore[call-arg, unused-ignore]
    enabled: NotRequired[bool]
