from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamoKeyTypeVariantLxtxoa(str, Enum):
    """The hash key type. Valid values are "STRING" or "NUMBER"
    """

    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


DynamoKeyTypeVariantLxtxoaOrStr: TypeAlias = Annotated[
    DynamoKeyTypeVariantLxtxoa | str, open_enum_validator(DynamoKeyTypeVariantLxtxoa)
]
