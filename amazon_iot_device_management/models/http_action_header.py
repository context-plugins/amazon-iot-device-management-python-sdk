from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpActionHeader(SdkBaseModel):
    """The HTTP action header."""

    key: str
    value: str


class HttpActionHeaderDict(TypedDict):
    key: str
    value: str
