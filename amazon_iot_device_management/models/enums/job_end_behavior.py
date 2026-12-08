from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobEndBehavior(str, Enum):
    STOP_ROLLOUT = "STOP_ROLLOUT"
    CANCEL = "CANCEL"
    FORCE_CANCEL = "FORCE_CANCEL"

    __str__ = str.__str__


JobEndBehaviorOrStr: TypeAlias = Annotated[JobEndBehavior | str, open_enum_validator(JobEndBehavior)]
