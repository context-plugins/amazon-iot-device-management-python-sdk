from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateStatusCertificateDescription(str, Enum):
    """The status of the certificate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


CertificateStatusCertificateDescriptionOrStr: TypeAlias = Annotated[
    CertificateStatusCertificateDescription | str, open_enum_validator(CertificateStatusCertificateDescription)
]
