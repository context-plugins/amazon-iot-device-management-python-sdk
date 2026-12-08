from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobEndBehaviorSchedulingConfig(str, Enum):
    """Specifies the end behavior for all job executions after a job reaches the selected <code>endTime</code>. If
    <code>endTime</code> is not selected when creating the job, then <code>endBehavior</code> does not apply."""

    STOP_ROLLOUT = "STOP_ROLLOUT"
    CANCEL = "CANCEL"
    FORCE_CANCEL = "FORCE_CANCEL"

    __str__ = str.__str__


JobEndBehaviorSchedulingConfigOrStr: TypeAlias = Annotated[
    JobEndBehaviorSchedulingConfig | str, open_enum_validator(JobEndBehaviorSchedulingConfig)
]
