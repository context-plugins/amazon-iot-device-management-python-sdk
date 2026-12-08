from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingConnectivity(SdkBaseModel):
    """The connectivity status of the thing."""

    connected: Optional[bool] = UNSET
    timestamp: Optional[int] = UNSET
    disconnect_reason: Optional[str] = Field(default=UNSET, alias="disconnectReason")


class ThingConnectivityDict(TypedDict):
    connected: NotRequired[bool]
    timestamp: NotRequired[int]
    disconnect_reason: NotRequired[str]
