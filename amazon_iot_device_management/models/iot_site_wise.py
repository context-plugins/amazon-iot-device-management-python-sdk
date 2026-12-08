from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_asset_property_value_entry import PutAssetPropertyValueEntry, PutAssetPropertyValueEntryDict


class IotSiteWise(SdkBaseModel):
    put_asset_property_value_entries: list[PutAssetPropertyValueEntry] = Field(alias="putAssetPropertyValueEntries")
    role_arn: str = Field(alias="roleArn")


class IotSiteWiseDict(TypedDict):
    put_asset_property_value_entries: list[PutAssetPropertyValueEntryDict]
    role_arn: str
