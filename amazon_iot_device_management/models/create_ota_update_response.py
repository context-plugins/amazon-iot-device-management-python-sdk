from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ota_update_status_create_ota_update_response import OtaUpdateStatusCreateOtaUpdateResponseOrStr


class CreateOtaUpdateResponse(SdkBaseModel):
    ota_update_id: Optional[str] = Field(default=UNSET, alias="otaUpdateId")
    aws_iot_job_id: Optional[str] = Field(default=UNSET, alias="awsIotJobId")
    ota_update_arn: Optional[str] = Field(default=UNSET, alias="otaUpdateArn")
    aws_iot_job_arn: Optional[str] = Field(default=UNSET, alias="awsIotJobArn")
    ota_update_status: Optional[OtaUpdateStatusCreateOtaUpdateResponseOrStr] = Field(
        default=UNSET, alias="otaUpdateStatus"
    )


class CreateOtaUpdateResponseDict(TypedDict):
    ota_update_id: NotRequired[str]
    aws_iot_job_id: NotRequired[str]
    ota_update_arn: NotRequired[str]
    aws_iot_job_arn: NotRequired[str]
    ota_update_status: NotRequired[OtaUpdateStatusCreateOtaUpdateResponseOrStr]
