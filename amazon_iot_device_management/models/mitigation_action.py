from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_params import ActionParams, ActionParamsDict


class MitigationAction(SdkBaseModel):
    """Describes which changes should be applied as part of a mitigation action."""

    name: Optional[str] = UNSET
    id: Optional[str] = UNSET
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    action_params: Optional[ActionParams] = Field(default=UNSET, alias="actionParams")


class MitigationActionDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    role_arn: NotRequired[str]
    action_params: NotRequired[ActionParamsDict]
