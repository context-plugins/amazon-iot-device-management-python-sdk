from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizerConfig(SdkBaseModel):
    """An object that specifies the authorization service for a domain."""

    default_authorizer_name: Optional[str] = Field(default=UNSET, alias="defaultAuthorizerName")
    allow_authorizer_override: Optional[bool] = Field(default=UNSET, alias="allowAuthorizerOverride")


class AuthorizerConfigDict(TypedDict):
    default_authorizer_name: NotRequired[str]
    allow_authorizer_override: NotRequired[bool]
