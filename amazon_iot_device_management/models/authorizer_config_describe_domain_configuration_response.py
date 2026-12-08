from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizerConfigDescribeDomainConfigurationResponse(SdkBaseModel):
    default_authorizer_name: Optional[str] = Field(default=UNSET, alias="defaultAuthorizerName")
    allow_authorizer_override: Optional[bool] = Field(default=UNSET, alias="allowAuthorizerOverride")


class AuthorizerConfigDescribeDomainConfigurationResponseDict(TypedDict):
    default_authorizer_name: NotRequired[str]
    allow_authorizer_override: NotRequired[bool]
