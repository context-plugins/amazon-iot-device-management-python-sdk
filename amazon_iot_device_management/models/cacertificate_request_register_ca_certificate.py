from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_mode_cacertificate_request import CertificateModeCacertificateRequestOrStr
from .registration_config import RegistrationConfig, RegistrationConfigDict
from .tag_model import TagModel, TagModelDict


class CacertificateRequestRegisterCaCertificate(SdkBaseModel):
    ca_certificate: str = Field(alias="caCertificate")
    """The PEM of a certificate."""

    verification_certificate: Optional[str] = Field(default=UNSET, alias="verificationCertificate")
    """The PEM of a certificate."""

    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="registrationConfig")
    """The registration configuration."""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the CA certificate.</p> <note> <p>For URI Request parameters use format:
    ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""

    certificate_mode: Optional[CertificateModeCacertificateRequestOrStr] = Field(default=UNSET, alias="certificateMode")
    """Describes the certificate mode in which the Certificate Authority (CA) will be registered. If the
    <code>verificationCertificate</code> field is not provided, set <code>certificateMode</code> to be
    <code>SNI_ONLY</code>. If the <code>verificationCertificate</code> field is provided, set
    <code>certificateMode</code> to be <code>DEFAULT</code>. When <code>certificateMode</code> is not provided, it
    defaults to <code>DEFAULT</code>. All the device certificates that are registered using this CA will be registered
    in the same certificate mode as the CA. For more information about certificate mode for device certificates, see <a
    href="https://docs.aws.amazon.com/iot/latest/apireference/API_CertificateDescription.html#iot-Type-CertificateDescription-certificateMode">
    certificate mode</a>."""


class CacertificateRequestRegisterCaCertificateDict(TypedDict):
    ca_certificate: str
    verification_certificate: NotRequired[str]
    registration_config: NotRequired[RegistrationConfigDict]
    tags: NotRequired[list[TagModelDict]]
    certificate_mode: NotRequired[CertificateModeCacertificateRequestOrStr]
