from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaModel(SdkBaseModel):
    function_arn: str = Field(alias="functionArn")


class LambdaModelDict(TypedDict):
    function_arn: str
