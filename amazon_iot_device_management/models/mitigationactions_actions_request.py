from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mitigation_action_params import MitigationActionParams, MitigationActionParamsDict
from .tag_model import TagModel, TagModelDict


class MitigationactionsActionsRequest(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that is used to apply the mitigation action."""

    action_params: MitigationActionParams = Field(alias="actionParams")
    """The set of parameters for this mitigation action. You can specify only one type of parameter (in other words, you
    can apply only one action for each defined mitigation action)."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the mitigation action."""


class MitigationactionsActionsRequestDict(TypedDict):
    role_arn: str
    action_params: MitigationActionParamsDict
    tags: NotRequired[list[TagModelDict]]
