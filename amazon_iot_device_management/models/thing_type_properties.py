from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingTypeProperties(SdkBaseModel):
    """The ThingTypeProperties contains information about the thing type including: a thing type description, and a list
    of searchable thing attribute names."""

    thing_type_description: Optional[str] = Field(default=UNSET, alias="thingTypeDescription")
    searchable_attributes: Optional[list[str]] = Field(default=UNSET, alias="searchableAttributes")


class ThingTypePropertiesDict(TypedDict):
    thing_type_description: NotRequired[str]
    searchable_attributes: NotRequired[list[str]]
