from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_target import SecurityProfileTarget, SecurityProfileTargetDict


class ListTargetsForSecurityProfileResponse(SdkBaseModel):
    security_profile_targets: Optional[list[SecurityProfileTarget]] = Field(
        default=UNSET, alias="securityProfileTargets"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListTargetsForSecurityProfileResponseDict(TypedDict):
    security_profile_targets: NotRequired[list[SecurityProfileTargetDict]]
    next_token: NotRequired[str]
