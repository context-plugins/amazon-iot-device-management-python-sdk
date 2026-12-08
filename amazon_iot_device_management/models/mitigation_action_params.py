from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_things_to_thing_group_params_variant_heqjjq import (
    AddThingsToThingGroupParamsVariantHeqjjq,
    AddThingsToThingGroupParamsVariantHeqjjqDict,
)
from .enable_io_t_logging_params_variant_gknfia import (
    EnableIoTLoggingParamsVariantGknfia,
    EnableIoTLoggingParamsVariantGknfiaDict,
)
from .publish_finding_to_sns_params_variant_stofzm import (
    PublishFindingToSnsParamsVariantStofzm,
    PublishFindingToSnsParamsVariantStofzmDict,
)
from .replace_default_policy_version_params_variant_itpawt import (
    ReplaceDefaultPolicyVersionParamsVariantItpawt,
    ReplaceDefaultPolicyVersionParamsVariantItpawtDict,
)
from .update_ca_certificate_params_variant_ctvkrf import (
    UpdateCaCertificateParamsVariantCtvkrf,
    UpdateCaCertificateParamsVariantCtvkrfDict,
)
from .update_device_certificate_params_variant_lninyx import (
    UpdateDeviceCertificateParamsVariantLninyx,
    UpdateDeviceCertificateParamsVariantLninyxDict,
)


class MitigationActionParams(SdkBaseModel):
    """The set of parameters for this mitigation action. You can specify only one type of parameter (in other words, you
    can apply only one action for each defined mitigation action)."""

    update_device_certificate_params: Optional[UpdateDeviceCertificateParamsVariantLninyx] = Field(
        default=UNSET, alias="updateDeviceCertificateParams"
    )
    update_ca_certificate_params: Optional[UpdateCaCertificateParamsVariantCtvkrf] = Field(
        default=UNSET, alias="updateCACertificateParams"
    )
    add_things_to_thing_group_params: Optional[AddThingsToThingGroupParamsVariantHeqjjq] = Field(
        default=UNSET, alias="addThingsToThingGroupParams"
    )
    replace_default_policy_version_params: Optional[ReplaceDefaultPolicyVersionParamsVariantItpawt] = Field(
        default=UNSET, alias="replaceDefaultPolicyVersionParams"
    )
    enable_io_t_logging_params: Optional[EnableIoTLoggingParamsVariantGknfia] = Field(
        default=UNSET, alias="enableIoTLoggingParams"
    )
    publish_finding_to_sns_params: Optional[PublishFindingToSnsParamsVariantStofzm] = Field(
        default=UNSET, alias="publishFindingToSnsParams"
    )


class MitigationActionParamsDict(TypedDict):
    update_device_certificate_params: NotRequired[UpdateDeviceCertificateParamsVariantLninyxDict]
    update_ca_certificate_params: NotRequired[UpdateCaCertificateParamsVariantCtvkrfDict]
    add_things_to_thing_group_params: NotRequired[AddThingsToThingGroupParamsVariantHeqjjqDict]
    replace_default_policy_version_params: NotRequired[ReplaceDefaultPolicyVersionParamsVariantItpawtDict]
    enable_io_t_logging_params: NotRequired[EnableIoTLoggingParamsVariantGknfiaDict]
    publish_finding_to_sns_params: NotRequired[PublishFindingToSnsParamsVariantStofzmDict]
