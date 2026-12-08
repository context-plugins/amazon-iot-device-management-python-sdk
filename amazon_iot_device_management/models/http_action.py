from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auth_model import AuthModel, AuthModelDict
from .http_action_header import HttpActionHeader, HttpActionHeaderDict


class HttpAction(SdkBaseModel):
    """Send data to an HTTPS endpoint."""

    url: str
    confirmation_url: Optional[str] = Field(default=UNSET, alias="confirmationUrl")
    headers: Optional[list[HttpActionHeader]] = UNSET
    auth: Optional[AuthModel] = UNSET


class HttpActionDict(TypedDict):
    url: str
    confirmation_url: NotRequired[str]
    headers: NotRequired[list[HttpActionHeaderDict]]
    auth: NotRequired[AuthModelDict]
