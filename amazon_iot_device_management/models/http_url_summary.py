from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpUrlSummary(SdkBaseModel):
    confirmation_url: Optional[str] = Field(default=UNSET, alias="confirmationUrl")


class HttpUrlSummaryDict(TypedDict):
    confirmation_url: NotRequired[str]
