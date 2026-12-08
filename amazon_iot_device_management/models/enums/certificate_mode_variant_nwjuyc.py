from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateModeVariantNwjuyc(str, Enum):
    """<p>The mode of the CA. </p> <p>All the device certificates that are registered using this CA will be registered
    in the same mode as the CA. For more information about certificate mode for device certificates, see <a
    href="https://docs.aws.amazon.com/iot/latest/apireference/API_CertificateDescription.html#iot-Type-CertificateDescription-certificateMode">certificate
    mode</a>.</p>"""

    DEFAULT = "DEFAULT"
    SNI_ONLY = "SNI_ONLY"

    __str__ = str.__str__


CertificateModeVariantNwjuycOrStr: TypeAlias = Annotated[
    CertificateModeVariantNwjuyc | str, open_enum_validator(CertificateModeVariantNwjuyc)
]
