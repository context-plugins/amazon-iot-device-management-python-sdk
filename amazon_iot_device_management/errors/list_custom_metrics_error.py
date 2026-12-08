from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListCustomMetricsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListCustomMetricsError:
    def map(self, status_code: int, content: bytes) -> ListCustomMetricsErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_custom_metrics_error_mapper: Final[ErrorMapper[ListCustomMetricsErrorBody]] = _ListCustomMetricsError()
