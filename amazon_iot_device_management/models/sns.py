from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_format_variant_hgqnrc import MessageFormatVariantHgqnrcOrStr


class Sns(SdkBaseModel):
    target_arn: str = Field(alias="targetArn")
    role_arn: str = Field(alias="roleArn")
    message_format: Optional[MessageFormatVariantHgqnrcOrStr] = Field(default=UNSET, alias="messageFormat")


class SnsDict(TypedDict):
    target_arn: str
    role_arn: str
    message_format: NotRequired[MessageFormatVariantHgqnrcOrStr]
