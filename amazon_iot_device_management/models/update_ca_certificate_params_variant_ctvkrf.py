from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.ca_certificate_update_action_update_ca_certificate_params import (
    CaCertificateUpdateActionUpdateCaCertificateParamsOrStr,
)


class UpdateCaCertificateParamsVariantCtvkrf(SdkBaseModel):
    action: CaCertificateUpdateActionUpdateCaCertificateParamsOrStr


class UpdateCaCertificateParamsVariantCtvkrfDict(TypedDict):
    action: CaCertificateUpdateActionUpdateCaCertificateParamsOrStr
