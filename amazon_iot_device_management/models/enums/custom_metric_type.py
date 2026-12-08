from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomMetricType(str, Enum):
    STRING_LIST = "string-list"
    IP_ADDRESS_LIST = "ip-address-list"
    NUMBER_LIST = "number-list"
    NUMBER = "number"

    __str__ = str.__str__


CustomMetricTypeOrStr: TypeAlias = Annotated[CustomMetricType | str, open_enum_validator(CustomMetricType)]
