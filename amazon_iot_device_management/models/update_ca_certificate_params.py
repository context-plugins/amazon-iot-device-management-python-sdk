from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.ca_certificate_update_action_update_ca_certificate_params import (
    CaCertificateUpdateActionUpdateCaCertificateParamsOrStr,
)


class UpdateCaCertificateParams(SdkBaseModel):
    """Parameters to define a mitigation action that changes the state of the CA certificate to inactive."""

    action: CaCertificateUpdateActionUpdateCaCertificateParamsOrStr


class UpdateCaCertificateParamsDict(TypedDict):
    action: CaCertificateUpdateActionUpdateCaCertificateParamsOrStr
