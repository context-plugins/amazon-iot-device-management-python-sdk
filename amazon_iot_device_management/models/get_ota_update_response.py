from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ota_update_info_get_ota_update_response import (
    OtaUpdateInfoGetOtaUpdateResponse,
    OtaUpdateInfoGetOtaUpdateResponseDict,
)


class GetOtaUpdateResponse(SdkBaseModel):
    ota_update_info: Optional[OtaUpdateInfoGetOtaUpdateResponse] = Field(default=UNSET, alias="otaUpdateInfo")


class GetOtaUpdateResponseDict(TypedDict):
    ota_update_info: NotRequired[OtaUpdateInfoGetOtaUpdateResponseDict]
