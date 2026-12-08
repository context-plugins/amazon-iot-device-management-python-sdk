from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action import Action, ActionDict
from .error_action import ErrorAction, ErrorActionDict


class TopicRule(SdkBaseModel):
    """Describes a rule."""

    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    sql: Optional[str] = UNSET
    description: Optional[str] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    actions: Optional[list[Action]] = UNSET
    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")
    aws_iot_sql_version: Optional[str] = Field(default=UNSET, alias="awsIotSqlVersion")
    error_action: Optional[ErrorAction] = Field(default=UNSET, alias="errorAction")


class TopicRuleDict(TypedDict):
    rule_name: NotRequired[str]
    sql: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    actions: NotRequired[list[ActionDict]]
    rule_disabled: NotRequired[bool]
    aws_iot_sql_version: NotRequired[str]
    error_action: NotRequired[ErrorActionDict]
