from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stream_file import StreamFile, StreamFileDict


class StreamInfoDescribeStreamResponse(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    stream_arn: Optional[str] = Field(default=UNSET, alias="streamArn")
    stream_version: Optional[int] = Field(default=UNSET, alias="streamVersion")
    description: Optional[str] = UNSET
    files: Optional[list[StreamFile]] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")


class StreamInfoDescribeStreamResponseDict(TypedDict):
    stream_id: NotRequired[str]
    stream_arn: NotRequired[str]
    stream_version: NotRequired[int]
    description: NotRequired[str]
    files: NotRequired[list[StreamFileDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    role_arn: NotRequired[str]
