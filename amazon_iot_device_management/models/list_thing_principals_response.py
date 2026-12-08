from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingPrincipalsResponse(SdkBaseModel):
    """The output from the ListThingPrincipals operation."""

    principals: Optional[list[str]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingPrincipalsResponseDict(TypedDict):
    principals: NotRequired[list[str]]
    next_token: NotRequired[str]
