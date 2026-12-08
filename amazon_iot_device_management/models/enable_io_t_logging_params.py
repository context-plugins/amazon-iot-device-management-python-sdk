from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level_enable_io_t_logging_params import LogLevelEnableIoTLoggingParamsOrStr


class EnableIoTLoggingParams(SdkBaseModel):
    """Parameters used when defining a mitigation action that enable Amazon Web Services IoT Core logging."""

    role_arn_for_logging: str = Field(alias="roleArnForLogging")
    log_level: LogLevelEnableIoTLoggingParamsOrStr = Field(alias="logLevel")


class EnableIoTLoggingParamsDict(TypedDict):
    role_arn_for_logging: str
    log_level: LogLevelEnableIoTLoggingParamsOrStr
