from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .topic_rule_list_item import TopicRuleListItem, TopicRuleListItemDict


class ListTopicRulesResponse(SdkBaseModel):
    """The output from the ListTopicRules operation."""

    rules: Optional[list[TopicRuleListItem]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListTopicRulesResponseDict(TypedDict):
    rules: NotRequired[list[TopicRuleListItemDict]]
    next_token: NotRequired[str]
