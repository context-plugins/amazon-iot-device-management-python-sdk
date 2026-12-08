from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .thing_type_properties import ThingTypeProperties, ThingTypePropertiesDict


class ThingTypesRequest(SdkBaseModel):
    thing_type_properties: Optional[ThingTypeProperties] = Field(default=UNSET, alias="thingTypeProperties")
    """The ThingTypeProperties contains information about the thing type including: a thing type description, and a list
    of searchable thing attribute names."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the thing type."""


class ThingTypesRequestDict(TypedDict):
    thing_type_properties: NotRequired[ThingTypePropertiesDict]
    tags: NotRequired[list[TagModelDict]]
