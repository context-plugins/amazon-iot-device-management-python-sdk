from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_summary import StreamSummary, StreamSummaryDict


class ListStreamsResponse(SdkBaseModel):
    streams: Optional[list[StreamSummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListStreamsResponseDict(TypedDict):
    streams: NotRequired[list[StreamSummaryDict]]
    next_token: NotRequired[str]
