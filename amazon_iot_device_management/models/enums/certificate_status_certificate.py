from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateStatusCertificate(str, Enum):
    """<p>The status of the certificate.</p> <p>The status value REGISTER_INACTIVE is deprecated and should not be
    used.</p>"""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


CertificateStatusCertificateOrStr: TypeAlias = Annotated[
    CertificateStatusCertificate | str, open_enum_validator(CertificateStatusCertificate)
]
