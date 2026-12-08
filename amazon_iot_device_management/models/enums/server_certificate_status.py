from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerCertificateStatus(str, Enum):
    INVALID = "INVALID"
    VALID = "VALID"

    __str__ = str.__str__


ServerCertificateStatusOrStr: TypeAlias = Annotated[
    ServerCertificateStatus | str, open_enum_validator(ServerCertificateStatus)
]
