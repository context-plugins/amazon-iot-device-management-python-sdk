from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.device_certificate_update_action_update_device_certificate_params import (
    DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr,
)


class UpdateDeviceCertificateParamsVariantLninyx(SdkBaseModel):
    action: DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr


class UpdateDeviceCertificateParamsVariantLninyxDict(TypedDict):
    action: DeviceCertificateUpdateActionUpdateDeviceCertificateParamsOrStr
