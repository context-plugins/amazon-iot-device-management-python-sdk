from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerStatusAuthorizerDescription(str, Enum):
    """The status of the authorizer."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


AuthorizerStatusAuthorizerDescriptionOrStr: TypeAlias = Annotated[
    AuthorizerStatusAuthorizerDescription | str, open_enum_validator(AuthorizerStatusAuthorizerDescription)
]
