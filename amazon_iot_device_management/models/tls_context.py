from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsContext(SdkBaseModel):
    """Specifies the TLS context to use for the test authorizer request."""

    server_name: Optional[str] = Field(default=UNSET, alias="serverName")


class TlsContextDict(TypedDict):
    server_name: NotRequired[str]
