from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldTypeField(str, Enum):
    """The data type of the field."""

    NUMBER = "Number"
    STRING = "String"
    BOOLEAN = "Boolean"

    __str__ = str.__str__


FieldTypeFieldOrStr: TypeAlias = Annotated[FieldTypeField | str, open_enum_validator(FieldTypeField)]
