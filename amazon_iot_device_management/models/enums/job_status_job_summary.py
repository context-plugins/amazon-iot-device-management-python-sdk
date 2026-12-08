from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusJobSummary(str, Enum):
    """The job summary status."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    DELETION_IN_PROGRESS = "DELETION_IN_PROGRESS"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


JobStatusJobSummaryOrStr: TypeAlias = Annotated[JobStatusJobSummary | str, open_enum_validator(JobStatusJobSummary)]
