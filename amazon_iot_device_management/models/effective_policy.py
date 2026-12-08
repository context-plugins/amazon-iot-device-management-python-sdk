from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectivePolicy(SdkBaseModel):
    """The policy that has the effect on the authorization results."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")


class EffectivePolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
