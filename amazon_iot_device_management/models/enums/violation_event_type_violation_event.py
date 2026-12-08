from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViolationEventTypeViolationEvent(str, Enum):
    """The type of violation event."""

    IN_ALARM = "in-alarm"
    ALARM_CLEARED = "alarm-cleared"
    ALARM_INVALIDATED = "alarm-invalidated"

    __str__ = str.__str__


ViolationEventTypeViolationEventOrStr: TypeAlias = Annotated[
    ViolationEventTypeViolationEvent | str, open_enum_validator(ViolationEventTypeViolationEvent)
]
