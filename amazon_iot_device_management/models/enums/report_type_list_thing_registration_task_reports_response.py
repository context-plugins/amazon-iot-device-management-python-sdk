from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportTypeListThingRegistrationTaskReportsResponse(str, Enum):
    """The type of task report."""

    ERRORS = "ERRORS"
    RESULTS = "RESULTS"

    __str__ = str.__str__


ReportTypeListThingRegistrationTaskReportsResponseOrStr: TypeAlias = Annotated[
    ReportTypeListThingRegistrationTaskReportsResponse | str,
    open_enum_validator(ReportTypeListThingRegistrationTaskReportsResponse),
]
