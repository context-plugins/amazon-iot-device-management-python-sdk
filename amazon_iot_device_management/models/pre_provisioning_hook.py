from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PreProvisioningHook(SdkBaseModel):
    payload_version: Optional[str] = Field(default=UNSET, alias="payloadVersion")
    target_arn: str = Field(alias="targetArn")


class PreProvisioningHookDict(TypedDict):
    payload_version: NotRequired[str]
    target_arn: str
