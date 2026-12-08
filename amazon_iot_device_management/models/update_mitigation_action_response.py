from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateMitigationActionResponse(SdkBaseModel):
    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    action_id: Optional[str] = Field(default=UNSET, alias="actionId")


class UpdateMitigationActionResponseDict(TypedDict):
    action_arn: NotRequired[str]
    action_id: NotRequired[str]
