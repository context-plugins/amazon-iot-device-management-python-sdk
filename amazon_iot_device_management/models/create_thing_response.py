from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateThingResponse(SdkBaseModel):
    """The output of the CreateThing operation."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")


class CreateThingResponseDict(TypedDict):
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
    thing_id: NotRequired[str]
