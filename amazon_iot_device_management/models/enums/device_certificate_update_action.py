from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceCertificateUpdateAction(str, Enum):
    DEACTIVATE = "DEACTIVATE"

    __str__ = str.__str__


DeviceCertificateUpdateActionOrStr: TypeAlias = Annotated[
    DeviceCertificateUpdateAction | str, open_enum_validator(DeviceCertificateUpdateAction)
]
