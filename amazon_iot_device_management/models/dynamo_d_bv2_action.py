from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_item import PutItem, PutItemDict


class DynamoDBv2Action(SdkBaseModel):
    """<p>Describes an action to write to a DynamoDB table.</p> <p>This DynamoDB action writes each attribute in the
    message payload into it's own column in the DynamoDB table.</p>"""

    role_arn: str = Field(alias="roleArn")
    put_item: PutItem = Field(alias="putItem")


class DynamoDBv2ActionDict(TypedDict):
    role_arn: str
    put_item: PutItemDict
