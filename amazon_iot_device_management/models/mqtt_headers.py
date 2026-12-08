from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_property import UserProperty, UserPropertyDict


class MqttHeaders(SdkBaseModel):
    """Specifies MQTT Version 5.0 headers information. For more information, see <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/mqtt.html"> MQTT</a> from Amazon Web Services IoT Core
    Developer Guide."""

    payload_format_indicator: Optional[str] = Field(default=UNSET, alias="payloadFormatIndicator")
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    response_topic: Optional[str] = Field(default=UNSET, alias="responseTopic")
    correlation_data: Optional[str] = Field(default=UNSET, alias="correlationData")
    message_expiry: Optional[str] = Field(default=UNSET, alias="messageExpiry")
    user_properties: Optional[list[UserProperty]] = Field(default=UNSET, alias="userProperties")


class MqttHeadersDict(TypedDict):
    payload_format_indicator: NotRequired[str]
    content_type: NotRequired[str]
    response_topic: NotRequired[str]
    correlation_data: NotRequired[str]
    message_expiry: NotRequired[str]
    user_properties: NotRequired[list[UserPropertyDict]]
