from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution import Execution, ExecutionDict


class DescribeJobExecutionResponse(SdkBaseModel):
    execution: Optional[Execution] = UNSET


class DescribeJobExecutionResponseDict(TypedDict):
    execution: NotRequired[ExecutionDict]
