from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AbortActionAbortCriteria(str, Enum):
    """The type of job action to take to initiate the job abort."""

    CANCEL = "CANCEL"

    __str__ = str.__str__


AbortActionAbortCriteriaOrStr: TypeAlias = Annotated[
    AbortActionAbortCriteria | str, open_enum_validator(AbortActionAbortCriteria)
]
