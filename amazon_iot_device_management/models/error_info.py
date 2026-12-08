from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorInfo(SdkBaseModel):
    """Error information."""

    code: Optional[str] = UNSET
    message: Optional[str] = UNSET


class ErrorInfoDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
