from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateMode(str, Enum):
    DEFAULT = "DEFAULT"
    SNI_ONLY = "SNI_ONLY"

    __str__ = str.__str__


CertificateModeOrStr: TypeAlias = Annotated[CertificateMode | str, open_enum_validator(CertificateMode)]
