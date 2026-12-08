from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .topic_rule_destination_variant_wjxyjn import (
    TopicRuleDestinationVariantWjxyjn,
    TopicRuleDestinationVariantWjxyjnDict,
)


class GetTopicRuleDestinationResponse(SdkBaseModel):
    topic_rule_destination: Optional[TopicRuleDestinationVariantWjxyjn] = Field(
        default=UNSET, alias="topicRuleDestination"
    )


class GetTopicRuleDestinationResponseDict(TypedDict):
    topic_rule_destination: NotRequired[TopicRuleDestinationVariantWjxyjnDict]
