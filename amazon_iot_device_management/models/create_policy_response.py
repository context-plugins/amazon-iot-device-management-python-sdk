from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePolicyResponse(SdkBaseModel):
    """The output from the CreatePolicy operation."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    policy_version_id: Optional[str] = Field(default=UNSET, alias="policyVersionId")


class CreatePolicyResponseDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
    policy_version_id: NotRequired[str]
