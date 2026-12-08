from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AbortAction(str, Enum):
    CANCEL = "CANCEL"

    __str__ = str.__str__


AbortActionOrStr: TypeAlias = Annotated[AbortAction | str, open_enum_validator(AbortAction)]
