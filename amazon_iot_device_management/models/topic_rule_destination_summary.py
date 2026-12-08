from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.topic_rule_destination_status_variant_hqukzz import TopicRuleDestinationStatusVariantHqukzzOrStr
from .http_url_summary import HttpUrlSummary, HttpUrlSummaryDict
from .vpc_destination_summary_topic_rule_destination_summary import (
    VpcDestinationSummaryTopicRuleDestinationSummary,
    VpcDestinationSummaryTopicRuleDestinationSummaryDict,
)


class TopicRuleDestinationSummary(SdkBaseModel):
    """Information about the topic rule destination."""

    arn: Optional[str] = UNSET
    status: Optional[TopicRuleDestinationStatusVariantHqukzzOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    http_url_summary: Optional[HttpUrlSummary] = Field(default=UNSET, alias="httpUrlSummary")
    vpc_destination_summary: Optional[VpcDestinationSummaryTopicRuleDestinationSummary] = Field(
        default=UNSET, alias="vpcDestinationSummary"
    )


class TopicRuleDestinationSummaryDict(TypedDict):
    arn: NotRequired[str]
    status: NotRequired[TopicRuleDestinationStatusVariantHqukzzOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    status_reason: NotRequired[str]
    http_url_summary: NotRequired[HttpUrlSummaryDict]
    vpc_destination_summary: NotRequired[VpcDestinationSummaryTopicRuleDestinationSummaryDict]
