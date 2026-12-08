from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetAwsIoTSecurityProfilesForTargetApi(SdkBaseModel):
    arn: str


class TargetAwsIoTSecurityProfilesForTargetApiDict(TypedDict):
    arn: str
