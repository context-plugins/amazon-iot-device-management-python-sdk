from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateRoleAliasResponse(SdkBaseModel):
    role_alias: Optional[str] = Field(default=UNSET, alias="roleAlias")
    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")


class UpdateRoleAliasResponseDict(TypedDict):
    role_alias: NotRequired[str]
    role_alias_arn: NotRequired[str]
