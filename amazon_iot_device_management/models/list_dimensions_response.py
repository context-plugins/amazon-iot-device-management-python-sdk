from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDimensionsResponse(SdkBaseModel):
    dimension_names: Optional[list[str]] = Field(default=UNSET, alias="dimensionNames")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListDimensionsResponseDict(TypedDict):
    dimension_names: NotRequired[list[str]]
    next_token: NotRequired[str]
