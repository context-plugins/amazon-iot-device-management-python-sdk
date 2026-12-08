from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaCertificateUpdateActionUpdateCaCertificateParams(str, Enum):
    """The action that you want to apply to the CA certificate. The only supported value is <code>DEACTIVATE</code>."""

    DEACTIVATE = "DEACTIVATE"

    __str__ = str.__str__


CaCertificateUpdateActionUpdateCaCertificateParamsOrStr: TypeAlias = Annotated[
    CaCertificateUpdateActionUpdateCaCertificateParams | str,
    open_enum_validator(CaCertificateUpdateActionUpdateCaCertificateParams),
]
