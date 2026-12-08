from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingRegistrationTasksResponse(SdkBaseModel):
    task_ids: Optional[list[str]] = Field(default=UNSET, alias="taskIds")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingRegistrationTasksResponseDict(TypedDict):
    task_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
