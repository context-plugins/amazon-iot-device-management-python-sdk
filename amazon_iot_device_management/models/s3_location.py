from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    """The S3 location."""

    bucket: Optional[str] = UNSET
    key: Optional[str] = UNSET
    version: Optional[str] = UNSET


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    version: NotRequired[str]
