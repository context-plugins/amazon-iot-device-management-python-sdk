from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RoleAliasDescriptionDescribeRoleAliasResponse(SdkBaseModel):
    role_alias: Optional[str] = Field(default=UNSET, alias="roleAlias")
    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    owner: Optional[str] = UNSET
    credential_duration_seconds: Optional[int] = Field(default=UNSET, alias="credentialDurationSeconds")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class RoleAliasDescriptionDescribeRoleAliasResponseDict(TypedDict):
    role_alias: NotRequired[str]
    role_alias_arn: NotRequired[str]
    role_arn: NotRequired[str]
    owner: NotRequired[str]
    credential_duration_seconds: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
