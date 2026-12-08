from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_registration_status_variant_iobaia import AutoRegistrationStatusVariantIobaiaOrStr
from .enums.ca_certificate_status_variant_fzwnvx import CaCertificateStatusVariantFzwnvxOrStr
from .enums.certificate_mode_variant_nwjuyc import CertificateModeVariantNwjuycOrStr
from .validity import Validity, ValidityDict


class CaCertificateDescription(SdkBaseModel):
    """Describes a CA certificate."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    status: Optional[CaCertificateStatusVariantFzwnvxOrStr] = UNSET
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    owned_by: Optional[str] = Field(default=UNSET, alias="ownedBy")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    auto_registration_status: Optional[AutoRegistrationStatusVariantIobaiaOrStr] = Field(
        default=UNSET, alias="autoRegistrationStatus"
    )
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    customer_version: Optional[int] = Field(default=UNSET, alias="customerVersion")
    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")
    validity: Optional[Validity] = UNSET
    certificate_mode: Optional[CertificateModeVariantNwjuycOrStr] = Field(default=UNSET, alias="certificateMode")


class CaCertificateDescriptionDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[CaCertificateStatusVariantFzwnvxOrStr]
    certificate_pem: NotRequired[str]
    owned_by: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    auto_registration_status: NotRequired[AutoRegistrationStatusVariantIobaiaOrStr]
    last_modified_date: NotRequired[RFC3339DateTime]
    customer_version: NotRequired[int]
    generation_id: NotRequired[str]
    validity: NotRequired[ValidityDict]
    certificate_mode: NotRequired[CertificateModeVariantNwjuycOrStr]
