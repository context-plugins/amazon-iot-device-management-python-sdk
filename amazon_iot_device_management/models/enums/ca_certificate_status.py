from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaCertificateStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


CaCertificateStatusOrStr: TypeAlias = Annotated[CaCertificateStatus | str, open_enum_validator(CaCertificateStatus)]
