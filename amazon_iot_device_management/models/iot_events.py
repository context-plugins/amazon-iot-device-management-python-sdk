from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IotEvents(SdkBaseModel):
    input_name: str = Field(alias="inputName")
    message_id: Optional[str] = Field(default=UNSET, alias="messageId")
    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    role_arn: str = Field(alias="roleArn")


class IotEventsDict(TypedDict):
    input_name: str
    message_id: NotRequired[str]
    batch_mode: NotRequired[bool]
    role_arn: str
