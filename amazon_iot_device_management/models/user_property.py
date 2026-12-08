from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserProperty(SdkBaseModel):
    """A key-value pair that you define in the header. Both the key and the value are either literal strings or valid <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/iot-substitution-templates.html">substitution
    templates</a>."""

    key: str
    value: str


class UserPropertyDict(TypedDict):
    key: str
    value: str
