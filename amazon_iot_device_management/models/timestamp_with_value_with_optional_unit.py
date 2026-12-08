from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimestampWithValueWithOptionalUnit(SdkBaseModel):
    value: str
    unit: Optional[str] = UNSET


class TimestampWithValueWithOptionalUnitDict(TypedDict):
    value: str
    unit: NotRequired[str]
