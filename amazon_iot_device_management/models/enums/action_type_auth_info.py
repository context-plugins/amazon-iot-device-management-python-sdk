from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeAuthInfo(str, Enum):
    """The type of action for which the principal is being authorized."""

    PUBLISH = "PUBLISH"
    SUBSCRIBE = "SUBSCRIBE"
    RECEIVE = "RECEIVE"
    CONNECT = "CONNECT"

    __str__ = str.__str__


ActionTypeAuthInfoOrStr: TypeAlias = Annotated[ActionTypeAuthInfo | str, open_enum_validator(ActionTypeAuthInfo)]
