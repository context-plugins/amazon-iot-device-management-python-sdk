from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerCertificateStatusServerCertificateSummary(str, Enum):
    """The status of the server certificate."""

    INVALID = "INVALID"
    VALID = "VALID"

    __str__ = str.__str__


ServerCertificateStatusServerCertificateSummaryOrStr: TypeAlias = Annotated[
    ServerCertificateStatusServerCertificateSummary | str,
    open_enum_validator(ServerCertificateStatusServerCertificateSummary),
]
