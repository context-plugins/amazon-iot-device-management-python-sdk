from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePolicyVersionResponse(SdkBaseModel):
    """The output of the CreatePolicyVersion operation."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    policy_version_id: Optional[str] = Field(default=UNSET, alias="policyVersionId")
    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")


class CreatePolicyVersionResponseDict(TypedDict):
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
    policy_version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
