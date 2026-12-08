from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_params import ActionParams, ActionParamsDict
from .enums.mitigation_action_type_describe_mitigation_action_response import (
    MitigationActionTypeDescribeMitigationActionResponseOrStr,
)


class DescribeMitigationActionResponse(SdkBaseModel):
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    action_type: Optional[MitigationActionTypeDescribeMitigationActionResponseOrStr] = Field(
        default=UNSET, alias="actionType"
    )
    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    action_params: Optional[ActionParams] = Field(default=UNSET, alias="actionParams")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class DescribeMitigationActionResponseDict(TypedDict):
    action_name: NotRequired[str]
    action_type: NotRequired[MitigationActionTypeDescribeMitigationActionResponseOrStr]
    action_arn: NotRequired[str]
    action_id: NotRequired[str]
    role_arn: NotRequired[str]
    action_params: NotRequired[ActionParamsDict]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
