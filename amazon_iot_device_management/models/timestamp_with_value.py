from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestampWithValue(SdkBaseModel):
    value: str
    unit: str


class TimestampWithValueDict(TypedDict):
    value: str
    unit: str
