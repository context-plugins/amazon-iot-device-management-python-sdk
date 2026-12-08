from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepFunctions(SdkBaseModel):
    execution_name_prefix: Optional[str] = Field(default=UNSET, alias="executionNamePrefix")
    state_machine_name: str = Field(alias="stateMachineName")
    role_arn: str = Field(alias="roleArn")


class StepFunctionsDict(TypedDict):
    execution_name_prefix: NotRequired[str]
    state_machine_name: str
    role_arn: str
