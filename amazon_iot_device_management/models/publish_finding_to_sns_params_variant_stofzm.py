from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PublishFindingToSnsParamsVariantStofzm(SdkBaseModel):
    topic_arn: str = Field(alias="topicArn")


class PublishFindingToSnsParamsVariantStofzmDict(TypedDict):
    topic_arn: str
