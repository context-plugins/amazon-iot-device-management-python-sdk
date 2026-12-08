from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetPropertyVariant(SdkBaseModel):
    """Contains an asset property value (of a single type)."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    integer_value: Optional[str] = Field(default=UNSET, alias="integerValue")
    double_value: Optional[str] = Field(default=UNSET, alias="doubleValue")
    boolean_value: Optional[str] = Field(default=UNSET, alias="booleanValue")


class AssetPropertyVariantDict(TypedDict):
    string_value: NotRequired[str]
    integer_value: NotRequired[str]
    double_value: NotRequired[str]
    boolean_value: NotRequired[str]
