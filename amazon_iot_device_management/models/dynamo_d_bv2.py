from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_item import PutItem, PutItemDict


class DynamoDBv2(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    put_item: PutItem = Field(alias="putItem")


class DynamoDBv2Dict(TypedDict):
    role_arn: str
    put_item: PutItemDict
