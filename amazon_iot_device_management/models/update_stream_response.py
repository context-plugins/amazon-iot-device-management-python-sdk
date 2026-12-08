from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStreamResponse(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    stream_arn: Optional[str] = Field(default=UNSET, alias="streamArn")
    description: Optional[str] = UNSET
    stream_version: Optional[int] = Field(default=UNSET, alias="streamVersion")


class UpdateStreamResponseDict(TypedDict):
    stream_id: NotRequired[str]
    stream_arn: NotRequired[str]
    description: NotRequired[str]
    stream_version: NotRequired[int]
