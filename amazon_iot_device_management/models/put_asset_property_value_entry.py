from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_property_value import AssetPropertyValue, AssetPropertyValueDict


class PutAssetPropertyValueEntry(SdkBaseModel):
    """An asset property value entry containing the following information."""

    entry_id: Optional[str] = Field(default=UNSET, alias="entryId")
    asset_id: Optional[str] = Field(default=UNSET, alias="assetId")
    property_id: Optional[str] = Field(default=UNSET, alias="propertyId")
    property_alias: Optional[str] = Field(default=UNSET, alias="propertyAlias")
    property_values: list[AssetPropertyValue] = Field(alias="propertyValues")


class PutAssetPropertyValueEntryDict(TypedDict):
    entry_id: NotRequired[str]
    asset_id: NotRequired[str]
    property_id: NotRequired[str]
    property_alias: NotRequired[str]
    property_values: list[AssetPropertyValueDict]
