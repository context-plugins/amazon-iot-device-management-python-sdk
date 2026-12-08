from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PreProvisioningHookProvisioningTemplatesRequest(SdkBaseModel):
    """Structure that contains <code>payloadVersion</code> and <code>targetArn</code>."""

    payload_version: Optional[str] = Field(default=UNSET, alias="payloadVersion")
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")


class PreProvisioningHookProvisioningTemplatesRequestDict(TypedDict):
    payload_version: NotRequired[str]
    target_arn: NotRequired[str]
