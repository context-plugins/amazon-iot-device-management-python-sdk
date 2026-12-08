from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location_stream_file import S3LocationStreamFile, S3LocationStreamFileDict


class StreamFile(SdkBaseModel):
    """Represents a file to stream."""

    file_id: Optional[int] = Field(default=UNSET, alias="fileId")
    s3_location: Optional[S3LocationStreamFile] = Field(default=UNSET, alias="s3Location")


class StreamFileDict(TypedDict):
    file_id: NotRequired[int]
    s3_location: NotRequired[S3LocationStreamFileDict]
