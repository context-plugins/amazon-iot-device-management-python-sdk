from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp_with_value_with_optional_unit import (
    TimestampWithValueWithOptionalUnit,
    TimestampWithValueWithOptionalUnitDict,
)


class LocationAction(SdkBaseModel):
    """The Amazon Location rule action sends device location updates from an MQTT message to an Amazon Location tracker
    resource."""

    role_arn: str = Field(alias="roleArn")
    tracker_name: str = Field(alias="trackerName")
    device_id: str = Field(alias="deviceId")
    timestamp: Optional[TimestampWithValueWithOptionalUnit] = UNSET
    latitude: str
    longitude: str


class LocationActionDict(TypedDict):
    role_arn: str
    tracker_name: str
    device_id: str
    timestamp: NotRequired[TimestampWithValueWithOptionalUnitDict]
    latitude: str
    longitude: str
