from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListOtaUpdatesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListOtaUpdatesError:
    def map(self, status_code: int, content: bytes) -> ListOtaUpdatesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_ota_updates_error_mapper: Final[ErrorMapper[ListOtaUpdatesErrorBody]] = _ListOtaUpdatesError()
