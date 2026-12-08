from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Bucket(SdkBaseModel):
    """A count of documents that meets a specific aggregation criteria."""

    key_value: Optional[str] = Field(default=UNSET, alias="keyValue")
    count: Optional[int] = UNSET


class BucketDict(TypedDict):
    key_value: NotRequired[str]
    count: NotRequired[int]
