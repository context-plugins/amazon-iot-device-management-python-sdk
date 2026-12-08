from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .headers_aws_io_t_rules_api import HeadersAwsIoTRulesApi, HeadersAwsIoTRulesApiDict


class Republish(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    topic: str
    qos: Optional[int] = UNSET
    headers: Optional[HeadersAwsIoTRulesApi] = UNSET


class RepublishDict(TypedDict):
    role_arn: str
    topic: str
    qos: NotRequired[int]
    headers: NotRequired[HeadersAwsIoTRulesApiDict]
