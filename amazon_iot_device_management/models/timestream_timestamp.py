from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamTimestamp(SdkBaseModel):
    """Describes how to interpret an application-defined timestamp value from an MQTT message payload and the precision
    of that value."""

    value: str
    unit: str


class TimestreamTimestampDict(TypedDict):
    value: str
    unit: str
