from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_asset_property_value_entry import PutAssetPropertyValueEntry, PutAssetPropertyValueEntryDict


class IotSiteWiseAction(SdkBaseModel):
    """Describes an action to send data from an MQTT message that triggered the rule to IoT SiteWise asset
    properties."""

    put_asset_property_value_entries: list[PutAssetPropertyValueEntry] = Field(alias="putAssetPropertyValueEntries")
    role_arn: str = Field(alias="roleArn")


class IotSiteWiseActionDict(TypedDict):
    put_asset_property_value_entries: list[PutAssetPropertyValueEntryDict]
    role_arn: str
