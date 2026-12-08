from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetAwsIoTDetectApi(SdkBaseModel):
    violation_ids: Optional[list[str]] = Field(default=UNSET, alias="violationIds")
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    behavior_name: Optional[str] = Field(default=UNSET, alias="behaviorName")


class TargetAwsIoTDetectApiDict(TypedDict):
    violation_ids: NotRequired[list[str]]
    security_profile_name: NotRequired[str]
    behavior_name: NotRequired[str]
