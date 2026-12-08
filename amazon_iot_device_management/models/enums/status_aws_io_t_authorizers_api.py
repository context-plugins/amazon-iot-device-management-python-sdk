from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTAuthorizersApi(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsIoTAuthorizersApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTAuthorizersApi | str, open_enum_validator(StatusAwsIoTAuthorizersApi)
]
