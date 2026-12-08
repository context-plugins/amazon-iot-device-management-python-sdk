from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceCertificateUpdateActionUpdateDeviceCertificateParams(str, Enum):
    """The action that you want to apply to the device certificate. The only supported value is
    <code>DEACTIVATE</code>."""

    DEACTIVATE = "DEACTIVATE"

    __str__ = str.__str__


DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr: TypeAlias = Annotated[
    DeviceCertificateUpdateActionUpdateDeviceCertificateParams | str,
    open_enum_validator(DeviceCertificateUpdateActionUpdateDeviceCertificateParams),
]
