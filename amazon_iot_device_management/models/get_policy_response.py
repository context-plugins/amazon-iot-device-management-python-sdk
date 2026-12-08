from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPolicyResponse(SdkBaseModel):
    """The output from the GetPolicy operation."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    default_version_id: Optional[str] = Field(default=UNSET, alias="defaultVersionId")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")


class GetPolicyResponseDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
    default_version_id: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    generation_id: NotRequired[str]
