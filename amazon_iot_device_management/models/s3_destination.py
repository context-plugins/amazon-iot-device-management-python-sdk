from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Destination(SdkBaseModel):
    """Describes the location of updated firmware in S3."""

    bucket: Optional[str] = UNSET
    prefix: Optional[str] = UNSET


class S3DestinationDict(TypedDict):
    bucket: NotRequired[str]
    prefix: NotRequired[str]
