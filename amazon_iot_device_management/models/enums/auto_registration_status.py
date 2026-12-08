from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRegistrationStatus(str, Enum):
    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


AutoRegistrationStatusOrStr: TypeAlias = Annotated[
    AutoRegistrationStatus | str, open_enum_validator(AutoRegistrationStatus)
]
