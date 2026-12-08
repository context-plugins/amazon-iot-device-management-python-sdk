from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_description_describe_authorizer_response import (
    AuthorizerDescriptionDescribeAuthorizerResponse,
    AuthorizerDescriptionDescribeAuthorizerResponseDict,
)


class DescribeAuthorizerResponse(SdkBaseModel):
    authorizer_description: Optional[AuthorizerDescriptionDescribeAuthorizerResponse] = Field(
        default=UNSET, alias="authorizerDescription"
    )


class DescribeAuthorizerResponseDict(TypedDict):
    authorizer_description: NotRequired[AuthorizerDescriptionDescribeAuthorizerResponseDict]
