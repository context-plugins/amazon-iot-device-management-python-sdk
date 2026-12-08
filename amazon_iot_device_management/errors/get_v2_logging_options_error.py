from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetV2LoggingOptionsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetV2LoggingOptionsError:
    def map(self, status_code: int, content: bytes) -> GetV2LoggingOptionsErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_v2_logging_options_error_mapper: Final[ErrorMapper[GetV2LoggingOptionsErrorBody]] = _GetV2LoggingOptionsError()
