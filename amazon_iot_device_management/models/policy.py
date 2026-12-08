from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Policy(SdkBaseModel):
    """Describes an IoT policy."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")


class PolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
