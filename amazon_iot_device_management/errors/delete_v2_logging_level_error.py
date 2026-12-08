from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteV2LoggingLevelErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteV2LoggingLevelError:
    def map(self, status_code: int, content: bytes) -> DeleteV2LoggingLevelErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_v2_logging_level_error_mapper: Final[ErrorMapper[DeleteV2LoggingLevelErrorBody]] = _DeleteV2LoggingLevelError()
