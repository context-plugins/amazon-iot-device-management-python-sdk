from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IotAnalyticsAction(SdkBaseModel):
    """Sends message data to an IoT Analytics channel."""

    channel_arn: Optional[str] = Field(default=UNSET, alias="channelArn")
    channel_name: Optional[str] = Field(default=UNSET, alias="channelName")
    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")


class IotAnalyticsActionDict(TypedDict):
    channel_arn: NotRequired[str]
    channel_name: NotRequired[str]
    batch_mode: NotRequired[bool]
    role_arn: NotRequired[str]
