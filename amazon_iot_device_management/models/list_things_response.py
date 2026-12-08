from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_attribute import ThingAttribute, ThingAttributeDict


class ListThingsResponse(SdkBaseModel):
    """The output from the ListThings operation."""

    things: Optional[list[ThingAttribute]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingsResponseDict(TypedDict):
    things: NotRequired[list[ThingAttributeDict]]
    next_token: NotRequired[str]
