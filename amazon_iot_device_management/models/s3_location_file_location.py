from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3LocationFileLocation(SdkBaseModel):
    bucket: Optional[str] = UNSET
    key: Optional[str] = UNSET
    version: Optional[str] = UNSET


class S3LocationFileLocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    version: NotRequired[str]
