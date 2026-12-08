from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListViolationEventsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListViolationEventsError:
    def map(self, status_code: int, content: bytes) -> ListViolationEventsErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_violation_events_error_mapper: Final[ErrorMapper[ListViolationEventsErrorBody]] = _ListViolationEventsError()
