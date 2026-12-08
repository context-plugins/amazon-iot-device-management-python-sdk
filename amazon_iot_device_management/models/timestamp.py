from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Timestamp(SdkBaseModel):
    time_in_seconds: str = Field(alias="timeInSeconds")
    offset_in_nanos: Optional[str] = Field(default=UNSET, alias="offsetInNanos")


class TimestampDict(TypedDict):
    time_in_seconds: str
    offset_in_nanos: NotRequired[str]
