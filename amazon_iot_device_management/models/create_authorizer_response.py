from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAuthorizerResponse(SdkBaseModel):
    authorizer_name: Optional[str] = Field(default=UNSET, alias="authorizerName")
    authorizer_arn: Optional[str] = Field(default=UNSET, alias="authorizerArn")


class CreateAuthorizerResponseDict(TypedDict):
    authorizer_name: NotRequired[str]
    authorizer_arn: NotRequired[str]
