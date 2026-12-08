from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkTypedExtrasModel
from .audit_check_details import AuditCheckDetails, AuditCheckDetailsDict
from .enums.audit_check_run_status_variant_incchi import AuditCheckRunStatusVariantIncchiOrStr


class AuditDetails(SdkTypedExtrasModel):
    check_run_status: Optional[AuditCheckRunStatusVariantIncchiOrStr] = Field(default=UNSET, alias="checkRunStatus")
    check_compliant: Optional[bool] = Field(default=UNSET, alias="checkCompliant")
    total_resources_count: Optional[int] = Field(default=UNSET, alias="totalResourcesCount")
    non_compliant_resources_count: Optional[int] = Field(default=UNSET, alias="nonCompliantResourcesCount")
    suppressed_non_compliant_resources_count: Optional[int] = Field(
        default=UNSET, alias="suppressedNonCompliantResourcesCount"
    )
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    message: Optional[str] = UNSET
    __pydantic_extra__: dict[str, AuditCheckDetails] = Field(init=False)


class AuditDetailsDict(TypedDict, extra_items=AuditCheckDetailsDict):  # type: ignore[call-arg, unused-ignore]
    check_run_status: NotRequired[AuditCheckRunStatusVariantIncchiOrStr]
    check_compliant: NotRequired[bool]
    total_resources_count: NotRequired[int]
    non_compliant_resources_count: NotRequired[int]
    suppressed_non_compliant_resources_count: NotRequired[int]
    error_code: NotRequired[str]
    message: NotRequired[str]
