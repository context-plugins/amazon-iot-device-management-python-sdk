from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location_file_location import S3LocationFileLocation, S3LocationFileLocationDict
from .stream_file_location import StreamFileLocation, StreamFileLocationDict


class FileLocation(SdkBaseModel):
    """The location of the OTA update."""

    stream: Optional[StreamFileLocation] = UNSET
    s3_location: Optional[S3LocationFileLocation] = Field(default=UNSET, alias="s3Location")


class FileLocationDict(TypedDict):
    stream: NotRequired[StreamFileLocationDict]
    s3_location: NotRequired[S3LocationFileLocationDict]
