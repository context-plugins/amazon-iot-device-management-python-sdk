from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusJob(str, Enum):
    """The status of the job, one of <code>IN_PROGRESS</code>, <code>CANCELED</code>, <code>DELETION_IN_PROGRESS</code>
    or <code>COMPLETED</code>."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    DELETION_IN_PROGRESS = "DELETION_IN_PROGRESS"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


JobStatusJobOrStr: TypeAlias = Annotated[JobStatusJob | str, open_enum_validator(JobStatusJob)]
