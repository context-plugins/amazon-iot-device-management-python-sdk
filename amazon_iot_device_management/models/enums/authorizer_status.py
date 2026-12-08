from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


AuthorizerStatusOrStr: TypeAlias = Annotated[AuthorizerStatus | str, open_enum_validator(AuthorizerStatus)]
