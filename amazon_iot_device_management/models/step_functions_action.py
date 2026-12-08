from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepFunctionsAction(SdkBaseModel):
    """Starts execution of a Step Functions state machine."""

    execution_name_prefix: Optional[str] = Field(default=UNSET, alias="executionNamePrefix")
    state_machine_name: str = Field(alias="stateMachineName")
    role_arn: str = Field(alias="roleArn")


class StepFunctionsActionDict(TypedDict):
    execution_name_prefix: NotRequired[str]
    state_machine_name: str
    role_arn: str
