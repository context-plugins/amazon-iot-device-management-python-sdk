from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DimensionsRequestUpdateDimension(SdkBaseModel):
    string_values: list[str] = Field(alias="stringValues")
    """Specifies the value or list of values for the dimension. For <code>TOPIC_FILTER</code> dimensions, this is a
    pattern used to match the MQTT topic (for example, "admin/#")."""


class DimensionsRequestUpdateDimensionDict(TypedDict):
    string_values: list[str]
