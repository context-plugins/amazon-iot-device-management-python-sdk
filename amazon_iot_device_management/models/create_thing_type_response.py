from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateThingTypeResponse(SdkBaseModel):
    """The output of the CreateThingType operation."""

    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    thing_type_arn: Optional[str] = Field(default=UNSET, alias="thingTypeArn")
    thing_type_id: Optional[str] = Field(default=UNSET, alias="thingTypeId")


class CreateThingTypeResponseDict(TypedDict):
    thing_type_name: NotRequired[str]
    thing_type_arn: NotRequired[str]
    thing_type_id: NotRequired[str]
