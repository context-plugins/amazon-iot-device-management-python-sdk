from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_properties import ClientProperties, ClientPropertiesDict


class Kafka(SdkBaseModel):
    destination_arn: str = Field(alias="destinationArn")
    topic: str
    key: Optional[str] = UNSET
    partition: Optional[str] = UNSET
    client_properties: ClientProperties = Field(alias="clientProperties")


class KafkaDict(TypedDict):
    destination_arn: str
    topic: str
    key: NotRequired[str]
    partition: NotRequired[str]
    client_properties: ClientPropertiesDict
