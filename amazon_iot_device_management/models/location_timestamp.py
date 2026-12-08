from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocationTimestamp(SdkBaseModel):
    """Describes how to interpret an application-defined timestamp value from an MQTT message payload and the precision
    of that value."""

    value: str
    unit: Optional[str] = UNSET


class LocationTimestampDict(TypedDict):
    value: str
    unit: NotRequired[str]
