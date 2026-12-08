from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PublishFindingToSnsParams(SdkBaseModel):
    """Parameters to define a mitigation action that publishes findings to Amazon SNS. You can implement your own custom
    actions in response to the Amazon SNS messages."""

    topic_arn: str = Field(alias="topicArn")


class PublishFindingToSnsParamsDict(TypedDict):
    topic_arn: str
