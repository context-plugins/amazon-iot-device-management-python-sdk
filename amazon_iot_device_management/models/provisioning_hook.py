from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProvisioningHook(SdkBaseModel):
    """Structure that contains <code>payloadVersion</code> and <code>targetArn</code>."""

    payload_version: Optional[str] = Field(default=UNSET, alias="payloadVersion")
    target_arn: str = Field(alias="targetArn")


class ProvisioningHookDict(TypedDict):
    payload_version: NotRequired[str]
    target_arn: str
