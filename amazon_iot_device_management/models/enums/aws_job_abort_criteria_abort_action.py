from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AwsJobAbortCriteriaAbortAction(str, Enum):
    CANCEL = "CANCEL"

    __str__ = str.__str__


AwsJobAbortCriteriaAbortActionOrStr: TypeAlias = Annotated[
    AwsJobAbortCriteriaAbortAction | str, open_enum_validator(AwsJobAbortCriteriaAbortAction)
]
