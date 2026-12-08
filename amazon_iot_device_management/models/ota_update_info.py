from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .additional_parameters import AdditionalParameters, AdditionalParametersDict
from .aws_job_executions_rollout_config_ota_update_info import (
    AwsJobExecutionsRolloutConfigOtaUpdateInfo,
    AwsJobExecutionsRolloutConfigOtaUpdateInfoDict,
)
from .aws_job_presigned_url_config_ota_update_info import (
    AwsJobPresignedUrlConfigOtaUpdateInfo,
    AwsJobPresignedUrlConfigOtaUpdateInfoDict,
)
from .enums.ota_update_status_ota_update_info import OtaUpdateStatusOtaUpdateInfoOrStr
from .enums.protocol import ProtocolOrStr
from .enums.target_selection_ota_update_info import TargetSelectionOtaUpdateInfoOrStr
from .error_info_ota_update_info import ErrorInfoOtaUpdateInfo, ErrorInfoOtaUpdateInfoDict
from .ota_update_file import OtaUpdateFile, OtaUpdateFileDict


class OtaUpdateInfo(SdkBaseModel):
    """Information about an OTA update."""

    ota_update_id: Optional[str] = Field(default=UNSET, alias="otaUpdateId")
    ota_update_arn: Optional[str] = Field(default=UNSET, alias="otaUpdateArn")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    description: Optional[str] = UNSET
    targets: Optional[list[str]] = UNSET
    protocols: Optional[list[ProtocolOrStr]] = UNSET
    aws_job_executions_rollout_config: Optional[AwsJobExecutionsRolloutConfigOtaUpdateInfo] = Field(
        default=UNSET, alias="awsJobExecutionsRolloutConfig"
    )
    aws_job_presigned_url_config: Optional[AwsJobPresignedUrlConfigOtaUpdateInfo] = Field(
        default=UNSET, alias="awsJobPresignedUrlConfig"
    )
    target_selection: Optional[TargetSelectionOtaUpdateInfoOrStr] = Field(default=UNSET, alias="targetSelection")
    ota_update_files: Optional[list[OtaUpdateFile]] = Field(default=UNSET, alias="otaUpdateFiles")
    ota_update_status: Optional[OtaUpdateStatusOtaUpdateInfoOrStr] = Field(default=UNSET, alias="otaUpdateStatus")
    aws_iot_job_id: Optional[str] = Field(default=UNSET, alias="awsIotJobId")
    aws_iot_job_arn: Optional[str] = Field(default=UNSET, alias="awsIotJobArn")
    error_info: Optional[ErrorInfoOtaUpdateInfo] = Field(default=UNSET, alias="errorInfo")
    additional_parameters: Optional[AdditionalParameters] = Field(default=UNSET, alias="additionalParameters")


class OtaUpdateInfoDict(TypedDict):
    ota_update_id: NotRequired[str]
    ota_update_arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    targets: NotRequired[list[str]]
    protocols: NotRequired[list[ProtocolOrStr]]
    aws_job_executions_rollout_config: NotRequired[AwsJobExecutionsRolloutConfigOtaUpdateInfoDict]
    aws_job_presigned_url_config: NotRequired[AwsJobPresignedUrlConfigOtaUpdateInfoDict]
    target_selection: NotRequired[TargetSelectionOtaUpdateInfoOrStr]
    ota_update_files: NotRequired[list[OtaUpdateFileDict]]
    ota_update_status: NotRequired[OtaUpdateStatusOtaUpdateInfoOrStr]
    aws_iot_job_id: NotRequired[str]
    aws_iot_job_arn: NotRequired[str]
    error_info: NotRequired[ErrorInfoOtaUpdateInfoDict]
    additional_parameters: NotRequired[AdditionalParametersDict]
