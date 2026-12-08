from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.topic_rule_destination_status_variant_hqukzz import TopicRuleDestinationStatusVariantHqukzzOrStr
from .http_url_properties import HttpUrlProperties, HttpUrlPropertiesDict
from .vpc_properties import VpcProperties, VpcPropertiesDict


class TopicRuleDestination(SdkBaseModel):
    """A topic rule destination."""

    arn: Optional[str] = UNSET
    status: Optional[TopicRuleDestinationStatusVariantHqukzzOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    http_url_properties: Optional[HttpUrlProperties] = Field(default=UNSET, alias="httpUrlProperties")
    vpc_properties: Optional[VpcProperties] = Field(default=UNSET, alias="vpcProperties")


class TopicRuleDestinationDict(TypedDict):
    arn: NotRequired[str]
    status: NotRequired[TopicRuleDestinationStatusVariantHqukzzOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    status_reason: NotRequired[str]
    http_url_properties: NotRequired[HttpUrlPropertiesDict]
    vpc_properties: NotRequired[VpcPropertiesDict]
