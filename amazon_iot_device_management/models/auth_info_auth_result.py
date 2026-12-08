from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_type_auth_info import ActionTypeAuthInfoOrStr


class AuthInfoAuthResult(SdkBaseModel):
    action_type: Optional[ActionTypeAuthInfoOrStr] = Field(default=UNSET, alias="actionType")
    resources: list[str]


class AuthInfoAuthResultDict(TypedDict):
    action_type: NotRequired[ActionTypeAuthInfoOrStr]
    resources: list[str]
