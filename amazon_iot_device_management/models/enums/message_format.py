from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageFormat(str, Enum):
    RAW = "RAW"
    JSON = "JSON"

    __str__ = str.__str__


MessageFormatOrStr: TypeAlias = Annotated[MessageFormat | str, open_enum_validator(MessageFormat)]
