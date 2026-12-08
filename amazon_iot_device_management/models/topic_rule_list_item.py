from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TopicRuleListItem(SdkBaseModel):
    """Describes a rule."""

    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    topic_pattern: Optional[str] = Field(default=UNSET, alias="topicPattern")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")


class TopicRuleListItemDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_name: NotRequired[str]
    topic_pattern: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    rule_disabled: NotRequired[bool]
