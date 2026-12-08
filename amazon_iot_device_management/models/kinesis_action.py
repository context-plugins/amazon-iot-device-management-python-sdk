from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KinesisAction(SdkBaseModel):
    """Describes an action to write data to an Amazon Kinesis stream."""

    role_arn: str = Field(alias="roleArn")
    stream_name: str = Field(alias="streamName")
    partition_key: Optional[str] = Field(default=UNSET, alias="partitionKey")


class KinesisActionDict(TypedDict):
    role_arn: str
    stream_name: str
    partition_key: NotRequired[str]
