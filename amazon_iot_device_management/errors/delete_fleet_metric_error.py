from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteFleetMetricErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteFleetMetricError:
    def map(self, status_code: int, content: bytes) -> DeleteFleetMetricErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_fleet_metric_error_mapper: Final[ErrorMapper[DeleteFleetMetricErrorBody]] = _DeleteFleetMetricError()
