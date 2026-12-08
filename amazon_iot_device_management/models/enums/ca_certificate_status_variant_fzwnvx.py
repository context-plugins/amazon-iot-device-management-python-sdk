from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaCertificateStatusVariantFzwnvx(str, Enum):
    """The status of a CA certificate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


CaCertificateStatusVariantFzwnvxOrStr: TypeAlias = Annotated[
    CaCertificateStatusVariantFzwnvx | str, open_enum_validator(CaCertificateStatusVariantFzwnvx)
]
