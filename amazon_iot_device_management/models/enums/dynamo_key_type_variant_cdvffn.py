from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamoKeyTypeVariantCdvffn(str, Enum):
    """The range key type. Valid values are "STRING" or "NUMBER"
    """

    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


DynamoKeyTypeVariantCdvffnOrStr: TypeAlias = Annotated[
    DynamoKeyTypeVariantCdvffn | str, open_enum_validator(DynamoKeyTypeVariantCdvffn)
]
