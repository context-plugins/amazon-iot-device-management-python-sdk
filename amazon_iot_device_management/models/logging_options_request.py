from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .logging_options_payload import LoggingOptionsPayload, LoggingOptionsPayloadDict


class LoggingOptionsRequest(SdkBaseModel):
    logging_options_payload: LoggingOptionsPayload = Field(alias="loggingOptionsPayload")
    """Describes the logging options payload."""


class LoggingOptionsRequestDict(TypedDict):
    logging_options_payload: LoggingOptionsPayloadDict
