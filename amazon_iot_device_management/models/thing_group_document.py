from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict


class ThingGroupDocument(SdkBaseModel):
    """The thing group search index document."""

    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    thing_group_description: Optional[str] = Field(default=UNSET, alias="thingGroupDescription")
    attributes: Optional[Attributes] = UNSET
    parent_group_names: Optional[list[str]] = Field(default=UNSET, alias="parentGroupNames")


class ThingGroupDocumentDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_id: NotRequired[str]
    thing_group_description: NotRequired[str]
    attributes: NotRequired[AttributesDict]
    parent_group_names: NotRequired[list[str]]
