from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.certificate_mode_certificate_description import CertificateModeCertificateDescriptionOrStr
from .enums.certificate_status_certificate_description import CertificateStatusCertificateDescriptionOrStr
from .transfer_data_certificate_description import (
    TransferDataCertificateDescription,
    TransferDataCertificateDescriptionDict,
)
from .validity import Validity, ValidityDict


class CertificateDescriptionAwsIoTCertificatesApi(SdkBaseModel):
    """Describes a certificate."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    ca_certificate_id: Optional[str] = Field(default=UNSET, alias="caCertificateId")
    status: Optional[CertificateStatusCertificateDescriptionOrStr] = UNSET
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    owned_by: Optional[str] = Field(default=UNSET, alias="ownedBy")
    previous_owned_by: Optional[str] = Field(default=UNSET, alias="previousOwnedBy")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    customer_version: Optional[int] = Field(default=UNSET, alias="customerVersion")
    transfer_data: Optional[TransferDataCertificateDescription] = Field(default=UNSET, alias="transferData")
    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")
    validity: Optional[Validity] = UNSET
    certificate_mode: Optional[CertificateModeCertificateDescriptionOrStr] = Field(
        default=UNSET, alias="certificateMode"
    )


class CertificateDescriptionAwsIoTCertificatesApiDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    ca_certificate_id: NotRequired[str]
    status: NotRequired[CertificateStatusCertificateDescriptionOrStr]
    certificate_pem: NotRequired[str]
    owned_by: NotRequired[str]
    previous_owned_by: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    customer_version: NotRequired[int]
    transfer_data: NotRequired[TransferDataCertificateDescriptionDict]
    generation_id: NotRequired[str]
    validity: NotRequired[ValidityDict]
    certificate_mode: NotRequired[CertificateModeCertificateDescriptionOrStr]
