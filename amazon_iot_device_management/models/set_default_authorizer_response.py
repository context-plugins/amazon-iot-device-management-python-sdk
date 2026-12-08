from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SetDefaultAuthorizerResponse(SdkBaseModel):
    authorizer_name: Optional[str] = Field(default=UNSET, alias="authorizerName")
    authorizer_arn: Optional[str] = Field(default=UNSET, alias="authorizerArn")


class SetDefaultAuthorizerResponseDict(TypedDict):
    authorizer_name: NotRequired[str]
    authorizer_arn: NotRequired[str]
