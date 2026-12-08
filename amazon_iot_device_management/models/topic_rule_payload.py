from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .error_action import ErrorAction, ErrorActionDict


class TopicRulePayload(SdkBaseModel):
    """Describes a rule."""

    sql: Optional[str] = UNSET
    description: Optional[str] = UNSET
    actions: Optional[list[Action]] = UNSET
    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")
    aws_iot_sql_version: Optional[str] = Field(default=UNSET, alias="awsIotSqlVersion")
    error_action: Optional[ErrorAction] = Field(default=UNSET, alias="errorAction")


class TopicRulePayloadDict(TypedDict):
    sql: NotRequired[str]
    description: NotRequired[str]
    actions: NotRequired[list[ActionDict]]
    rule_disabled: NotRequired[bool]
    aws_iot_sql_version: NotRequired[str]
    error_action: NotRequired[ErrorActionDict]
