from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingsInBillingGroupResponse(SdkBaseModel):
    things: Optional[list[str]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingsInBillingGroupResponseDict(TypedDict):
    things: NotRequired[list[str]]
    next_token: NotRequired[str]
