from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .topic_rule_payload import TopicRulePayload, TopicRulePayloadDict


class RulesRequest(SdkBaseModel):
    topic_rule_payload: TopicRulePayload = Field(alias="topicRulePayload")
    """Describes a rule."""


class RulesRequestDict(TypedDict):
    topic_rule_payload: TopicRulePayloadDict
