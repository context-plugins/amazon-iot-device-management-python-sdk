from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_describe_thing_registration_task_response import StatusDescribeThingRegistrationTaskResponseOrStr


class DescribeThingRegistrationTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    input_file_bucket: Optional[str] = Field(default=UNSET, alias="inputFileBucket")
    input_file_key: Optional[str] = Field(default=UNSET, alias="inputFileKey")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    status: Optional[StatusDescribeThingRegistrationTaskResponseOrStr] = UNSET
    message: Optional[str] = UNSET
    success_count: Optional[int] = Field(default=UNSET, alias="successCount")
    failure_count: Optional[int] = Field(default=UNSET, alias="failureCount")
    percentage_progress: Optional[int] = Field(default=UNSET, alias="percentageProgress")


class DescribeThingRegistrationTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    template_body: NotRequired[str]
    input_file_bucket: NotRequired[str]
    input_file_key: NotRequired[str]
    role_arn: NotRequired[str]
    status: NotRequired[StatusDescribeThingRegistrationTaskResponseOrStr]
    message: NotRequired[str]
    success_count: NotRequired[int]
    failure_count: NotRequired[int]
    percentage_progress: NotRequired[int]
