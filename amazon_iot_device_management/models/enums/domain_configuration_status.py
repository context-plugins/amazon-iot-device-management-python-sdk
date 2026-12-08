from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainConfigurationStatus(str, Enum):
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DomainConfigurationStatusOrStr: TypeAlias = Annotated[
    DomainConfigurationStatus | str, open_enum_validator(DomainConfigurationStatus)
]
