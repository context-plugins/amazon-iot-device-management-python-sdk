from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamoKeyType(str, Enum):
    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


DynamoKeyTypeOrStr: TypeAlias = Annotated[DynamoKeyType | str, open_enum_validator(DynamoKeyType)]
