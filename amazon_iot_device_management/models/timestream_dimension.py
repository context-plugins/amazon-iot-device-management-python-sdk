from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamDimension(SdkBaseModel):
    """Metadata attributes of the time series that are written in each measure record."""

    name: str
    value: str


class TimestreamDimensionDict(TypedDict):
    name: str
    value: str
