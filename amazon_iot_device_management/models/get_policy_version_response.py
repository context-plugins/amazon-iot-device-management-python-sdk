from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPolicyVersionResponse(SdkBaseModel):
    """The output from the GetPolicyVersion operation."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    policy_version_id: Optional[str] = Field(default=UNSET, alias="policyVersionId")
    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")


class GetPolicyVersionResponseDict(TypedDict):
    policy_arn: NotRequired[str]
    policy_name: NotRequired[str]
    policy_document: NotRequired[str]
    policy_version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    generation_id: NotRequired[str]
