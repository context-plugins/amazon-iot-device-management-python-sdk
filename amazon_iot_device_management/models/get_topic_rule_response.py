from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class GetTopicRuleResponse(SdkBaseModel):
    """The output from the GetTopicRule operation."""

    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    rule: Optional[Rule] = UNSET


class GetTopicRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
    rule: NotRequired[RuleDict]
