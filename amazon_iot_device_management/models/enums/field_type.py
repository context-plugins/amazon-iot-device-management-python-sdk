from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldType(str, Enum):
    NUMBER = "Number"
    STRING = "String"
    BOOLEAN = "Boolean"

    __str__ = str.__str__


FieldTypeOrStr: TypeAlias = Annotated[FieldType | str, open_enum_validator(FieldType)]
