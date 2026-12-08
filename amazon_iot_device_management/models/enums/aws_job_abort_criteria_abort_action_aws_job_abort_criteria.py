from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AwsJobAbortCriteriaAbortActionAwsJobAbortCriteria(str, Enum):
    """The type of job action to take to initiate the job abort."""

    CANCEL = "CANCEL"

    __str__ = str.__str__


AwsJobAbortCriteriaAbortActionAwsJobAbortCriteriaOrStr: TypeAlias = Annotated[
    AwsJobAbortCriteriaAbortActionAwsJobAbortCriteria | str,
    open_enum_validator(AwsJobAbortCriteriaAbortActionAwsJobAbortCriteria),
]
