from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_alias_description_describe_role_alias_response import (
    RoleAliasDescriptionDescribeRoleAliasResponse,
    RoleAliasDescriptionDescribeRoleAliasResponseDict,
)


class DescribeRoleAliasResponse(SdkBaseModel):
    role_alias_description: Optional[RoleAliasDescriptionDescribeRoleAliasResponse] = Field(
        default=UNSET, alias="roleAliasDescription"
    )


class DescribeRoleAliasResponseDict(TypedDict):
    role_alias_description: NotRequired[RoleAliasDescriptionDescribeRoleAliasResponseDict]
