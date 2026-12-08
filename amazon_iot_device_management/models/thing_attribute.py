from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict


class ThingAttribute(SdkBaseModel):
    """The properties of the thing, including thing name, thing type name, and a list of thing attributes."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    attributes: Optional[Attributes] = UNSET
    version: Optional[int] = UNSET


class ThingAttributeDict(TypedDict):
    thing_name: NotRequired[str]
    thing_type_name: NotRequired[str]
    thing_arn: NotRequired[str]
    attributes: NotRequired[AttributesDict]
    version: NotRequired[int]
