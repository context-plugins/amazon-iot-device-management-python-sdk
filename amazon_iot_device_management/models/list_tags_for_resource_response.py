from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
