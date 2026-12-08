from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3DestinationDestination(SdkBaseModel):
    bucket: Optional[str] = UNSET
    prefix: Optional[str] = UNSET


class S3DestinationDestinationDict(TypedDict):
    bucket: NotRequired[str]
    prefix: NotRequired[str]
