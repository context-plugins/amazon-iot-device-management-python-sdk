from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MqttContext(SdkBaseModel):
    """Specifies the MQTT context to use for the test authorizer request"""

    username: Optional[str] = UNSET
    password: Optional[str] = UNSET
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")


class MqttContextDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    client_id: NotRequired[str]
