from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict
from .connectivity import Connectivity, ConnectivityDict


class ThingDocument(SdkBaseModel):
    """The thing search index document."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    thing_group_names: Optional[list[str]] = Field(default=UNSET, alias="thingGroupNames")
    attributes: Optional[Attributes] = UNSET
    shadow: Optional[str] = UNSET
    device_defender: Optional[str] = Field(default=UNSET, alias="deviceDefender")
    connectivity: Optional[Connectivity] = UNSET


class ThingDocumentDict(TypedDict):
    thing_name: NotRequired[str]
    thing_id: NotRequired[str]
    thing_type_name: NotRequired[str]
    thing_group_names: NotRequired[list[str]]
    attributes: NotRequired[AttributesDict]
    shadow: NotRequired[str]
    device_defender: NotRequired[str]
    connectivity: NotRequired[ConnectivityDict]
