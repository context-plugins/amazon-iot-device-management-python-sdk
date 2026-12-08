from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Sqs(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    queue_url: str = Field(alias="queueUrl")
    use_base64: Optional[bool] = Field(default=UNSET, alias="useBase64")


class SqsDict(TypedDict):
    role_arn: str
    queue_url: str
    use_base64: NotRequired[bool]
