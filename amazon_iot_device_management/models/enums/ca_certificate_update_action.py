from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaCertificateUpdateAction(str, Enum):
    DEACTIVATE = "DEACTIVATE"

    __str__ = str.__str__


CaCertificateUpdateActionOrStr: TypeAlias = Annotated[
    CaCertificateUpdateAction | str, open_enum_validator(CaCertificateUpdateAction)
]
