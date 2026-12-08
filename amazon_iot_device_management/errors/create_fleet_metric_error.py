from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateFleetMetricErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateFleetMetricError:
    def map(self, status_code: int, content: bytes) -> CreateFleetMetricErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487 | 488 | 489 | 490:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_fleet_metric_error_mapper: Final[ErrorMapper[CreateFleetMetricErrorBody]] = _CreateFleetMetricError()
