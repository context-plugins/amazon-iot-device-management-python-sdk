from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaCertificateStatusCaCertificate(str, Enum):
    """<p>The status of the CA certificate.</p> <p>The status value REGISTER_INACTIVE is deprecated and should not be
    used.</p>"""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


CaCertificateStatusCaCertificateOrStr: TypeAlias = Annotated[
    CaCertificateStatusCaCertificate | str, open_enum_validator(CaCertificateStatusCaCertificate)
]
