from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .headers import Headers, HeadersDict


class HttpContext(SdkBaseModel):
    """Specifies the HTTP context to use for the test authorizer request."""

    headers: Optional[Headers] = UNSET
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")


class HttpContextDict(TypedDict):
    headers: NotRequired[HeadersDict]
    query_string: NotRequired[str]
