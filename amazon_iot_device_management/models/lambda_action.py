from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaAction(SdkBaseModel):
    """Describes an action to invoke a Lambda function."""

    function_arn: str = Field(alias="functionArn")


class LambdaActionDict(TypedDict):
    function_arn: str
