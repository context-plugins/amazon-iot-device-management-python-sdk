from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .behavior_active_violation import BehaviorActiveViolation, BehaviorActiveViolationDict
from .enums.verification_state_active_violation import VerificationStateActiveViolationOrStr
from .last_violation_value import LastViolationValue, LastViolationValueDict
from .violation_event_additional_info_active_violation import (
    ViolationEventAdditionalInfoActiveViolation,
    ViolationEventAdditionalInfoActiveViolationDict,
)


class ActiveViolation(SdkBaseModel):
    """Information about an active Device Defender security profile behavior violation."""

    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    behavior: Optional[BehaviorActiveViolation] = UNSET
    last_violation_value: Optional[LastViolationValue] = Field(default=UNSET, alias="lastViolationValue")
    violation_event_additional_info: Optional[ViolationEventAdditionalInfoActiveViolation] = Field(
        default=UNSET, alias="violationEventAdditionalInfo"
    )
    verification_state: Optional[VerificationStateActiveViolationOrStr] = Field(
        default=UNSET, alias="verificationState"
    )
    verification_state_description: Optional[str] = Field(default=UNSET, alias="verificationStateDescription")
    last_violation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastViolationTime")
    violation_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="violationStartTime")


class ActiveViolationDict(TypedDict):
    violation_id: NotRequired[str]
    thing_name: NotRequired[str]
    security_profile_name: NotRequired[str]
    behavior: NotRequired[BehaviorActiveViolationDict]
    last_violation_value: NotRequired[LastViolationValueDict]
    violation_event_additional_info: NotRequired[ViolationEventAdditionalInfoActiveViolationDict]
    verification_state: NotRequired[VerificationStateActiveViolationOrStr]
    verification_state_description: NotRequired[str]
    last_violation_time: NotRequired[RFC3339DateTime]
    violation_start_time: NotRequired[RFC3339DateTime]
