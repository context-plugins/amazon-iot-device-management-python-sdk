from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_payload_thing_group_properties import (
    AttributePayloadThingGroupProperties,
    AttributePayloadThingGroupPropertiesDict,
)


class ThingGroupPropertiesDescribeThingGroupResponse(SdkBaseModel):
    thing_group_description: Optional[str] = Field(default=UNSET, alias="thingGroupDescription")
    attribute_payload: Optional[AttributePayloadThingGroupProperties] = Field(default=UNSET, alias="attributePayload")


class ThingGroupPropertiesDescribeThingGroupResponseDict(TypedDict):
    thing_group_description: NotRequired[str]
    attribute_payload: NotRequired[AttributePayloadThingGroupPropertiesDict]
