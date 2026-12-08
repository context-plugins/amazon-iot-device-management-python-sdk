from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamSummary(SdkBaseModel):
    """A summary of a stream."""

    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    stream_arn: Optional[str] = Field(default=UNSET, alias="streamArn")
    stream_version: Optional[int] = Field(default=UNSET, alias="streamVersion")
    description: Optional[str] = UNSET


class StreamSummaryDict(TypedDict):
    stream_id: NotRequired[str]
    stream_arn: NotRequired[str]
    stream_version: NotRequired[int]
    description: NotRequired[str]
