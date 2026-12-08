from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    named_shadow_names: Optional[list[str]] = Field(default=UNSET, alias="namedShadowNames")


class FilterDict(TypedDict):
    named_shadow_names: NotRequired[list[str]]
