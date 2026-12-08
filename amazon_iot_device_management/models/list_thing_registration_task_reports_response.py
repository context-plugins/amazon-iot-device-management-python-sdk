from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.report_type_list_thing_registration_task_reports_response import (
    ReportTypeListThingRegistrationTaskReportsResponseOrStr,
)


class ListThingRegistrationTaskReportsResponse(SdkBaseModel):
    resource_links: Optional[list[str]] = Field(default=UNSET, alias="resourceLinks")
    report_type: Optional[ReportTypeListThingRegistrationTaskReportsResponseOrStr] = Field(
        default=UNSET, alias="reportType"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingRegistrationTaskReportsResponseDict(TypedDict):
    resource_links: NotRequired[list[str]]
    report_type: NotRequired[ReportTypeListThingRegistrationTaskReportsResponseOrStr]
    next_token: NotRequired[str]
