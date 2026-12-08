from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.device_certificate_update_action_update_device_certificate_params import (
    DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr,
)


class UpdateDeviceCertificateParams(SdkBaseModel):
    """Parameters to define a mitigation action that changes the state of the device certificate to inactive."""

    action: DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr


class UpdateDeviceCertificateParamsDict(TypedDict):
    action: DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr
