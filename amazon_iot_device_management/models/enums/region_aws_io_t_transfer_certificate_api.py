from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionAwsIoTTransferCertificateApi(str, Enum):
    CN_NORTH_1 = "cn-north-1"
    CN_NORTHWEST_1 = "cn-northwest-1"

    __str__ = str.__str__


RegionAwsIoTTransferCertificateApiOrStr: TypeAlias = Annotated[
    RegionAwsIoTTransferCertificateApi | str, open_enum_validator(RegionAwsIoTTransferCertificateApi)
]
