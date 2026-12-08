from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirehoseAction(SdkBaseModel):
    """Describes an action that writes data to an Amazon Kinesis Firehose stream."""

    role_arn: str = Field(alias="roleArn")
    delivery_stream_name: str = Field(alias="deliveryStreamName")
    separator: Optional[str] = UNSET
    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")


class FirehoseActionDict(TypedDict):
    role_arn: str
    delivery_stream_name: str
    separator: NotRequired[str]
    batch_mode: NotRequired[bool]
