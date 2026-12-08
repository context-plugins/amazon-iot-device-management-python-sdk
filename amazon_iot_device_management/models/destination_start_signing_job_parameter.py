from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination_destination import S3DestinationDestination, S3DestinationDestinationDict


class DestinationStartSigningJobParameter(SdkBaseModel):
    s3_destination: Optional[S3DestinationDestination] = Field(default=UNSET, alias="s3Destination")


class DestinationStartSigningJobParameterDict(TypedDict):
    s3_destination: NotRequired[S3DestinationDestinationDict]
