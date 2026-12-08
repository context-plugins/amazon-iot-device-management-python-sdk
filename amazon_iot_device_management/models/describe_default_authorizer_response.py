from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_description_describe_default_authorizer_response import (
    AuthorizerDescriptionDescribeDefaultAuthorizerResponse,
    AuthorizerDescriptionDescribeDefaultAuthorizerResponseDict,
)


class DescribeDefaultAuthorizerResponse(SdkBaseModel):
    authorizer_description: Optional[AuthorizerDescriptionDescribeDefaultAuthorizerResponse] = Field(
        default=UNSET, alias="authorizerDescription"
    )


class DescribeDefaultAuthorizerResponseDict(TypedDict):
    authorizer_description: NotRequired[AuthorizerDescriptionDescribeDefaultAuthorizerResponseDict]
