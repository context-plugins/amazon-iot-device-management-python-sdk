from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SqsAction(SdkBaseModel):
    """Describes an action to publish data to an Amazon SQS queue."""

    role_arn: str = Field(alias="roleArn")
    queue_url: str = Field(alias="queueUrl")
    use_base64: Optional[bool] = Field(default=UNSET, alias="useBase64")


class SqsActionDict(TypedDict):
    role_arn: str
    queue_url: str
    use_base64: NotRequired[bool]
