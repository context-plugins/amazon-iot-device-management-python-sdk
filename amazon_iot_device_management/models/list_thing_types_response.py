from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_type_definition import ThingTypeDefinition, ThingTypeDefinitionDict


class ListThingTypesResponse(SdkBaseModel):
    """The output for the ListThingTypes operation."""

    thing_types: Optional[list[ThingTypeDefinition]] = Field(default=UNSET, alias="thingTypes")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingTypesResponseDict(TypedDict):
    thing_types: NotRequired[list[ThingTypeDefinitionDict]]
    next_token: NotRequired[str]
