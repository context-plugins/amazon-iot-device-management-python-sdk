from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIndicesResponse(SdkBaseModel):
    index_names: Optional[list[str]] = Field(default=UNSET, alias="indexNames")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListIndicesResponseDict(TypedDict):
    index_names: NotRequired[list[str]]
    next_token: NotRequired[str]
