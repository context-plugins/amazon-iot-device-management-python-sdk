from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .behavior_violation_event import BehaviorViolationEvent, BehaviorViolationEventDict
from .enums.verification_state_violation_event import VerificationStateViolationEventOrStr
from .enums.violation_event_type_violation_event import ViolationEventTypeViolationEventOrStr
from .metric_value_violation_event import MetricValueViolationEvent, MetricValueViolationEventDict
from .violation_event_additional_info_violation_event import (
    ViolationEventAdditionalInfoViolationEvent,
    ViolationEventAdditionalInfoViolationEventDict,
)


class ViolationEvent(SdkBaseModel):
    """Information about a Device Defender security profile behavior violation."""

    violation_id: Optional[str] = Field(default=UNSET, alias="violationId")
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    behavior: Optional[BehaviorViolationEvent] = UNSET
    metric_value: Optional[MetricValueViolationEvent] = Field(default=UNSET, alias="metricValue")
    violation_event_additional_info: Optional[ViolationEventAdditionalInfoViolationEvent] = Field(
        default=UNSET, alias="violationEventAdditionalInfo"
    )
    violation_event_type: Optional[ViolationEventTypeViolationEventOrStr] = Field(
        default=UNSET, alias="violationEventType"
    )
    verification_state: Optional[VerificationStateViolationEventOrStr] = Field(default=UNSET, alias="verificationState")
    verification_state_description: Optional[str] = Field(default=UNSET, alias="verificationStateDescription")
    violation_event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="violationEventTime")


class ViolationEventDict(TypedDict):
    violation_id: NotRequired[str]
    thing_name: NotRequired[str]
    security_profile_name: NotRequired[str]
    behavior: NotRequired[BehaviorViolationEventDict]
    metric_value: NotRequired[MetricValueViolationEventDict]
    violation_event_additional_info: NotRequired[ViolationEventAdditionalInfoViolationEventDict]
    violation_event_type: NotRequired[ViolationEventTypeViolationEventOrStr]
    verification_state: NotRequired[VerificationStateViolationEventOrStr]
    verification_state_description: NotRequired[str]
    violation_event_time: NotRequired[RFC3339DateTime]
