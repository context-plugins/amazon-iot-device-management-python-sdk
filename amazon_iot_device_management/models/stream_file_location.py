from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamFileLocation(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    file_id: Optional[int] = Field(default=UNSET, alias="fileId")


class StreamFileLocationDict(TypedDict):
    stream_id: NotRequired[str]
    file_id: NotRequired[int]
