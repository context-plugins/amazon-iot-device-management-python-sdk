from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingTypePropertiesVariantOenqfn(SdkBaseModel):
    thing_type_description: Optional[str] = Field(default=UNSET, alias="thingTypeDescription")
    searchable_attributes: Optional[list[str]] = Field(default=UNSET, alias="searchableAttributes")


class ThingTypePropertiesVariantOenqfnDict(TypedDict):
    thing_type_description: NotRequired[str]
    searchable_attributes: NotRequired[list[str]]
