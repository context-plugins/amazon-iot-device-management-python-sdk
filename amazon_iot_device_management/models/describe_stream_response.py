from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_info_describe_stream_response import StreamInfoDescribeStreamResponse, StreamInfoDescribeStreamResponseDict


class DescribeStreamResponse(SdkBaseModel):
    stream_info: Optional[StreamInfoDescribeStreamResponse] = Field(default=UNSET, alias="streamInfo")


class DescribeStreamResponseDict(TypedDict):
    stream_info: NotRequired[StreamInfoDescribeStreamResponseDict]
