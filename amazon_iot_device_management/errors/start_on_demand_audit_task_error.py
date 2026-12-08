from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

StartOnDemandAuditTaskErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _StartOnDemandAuditTaskError:
    def map(self, status_code: int, content: bytes) -> StartOnDemandAuditTaskErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


start_on_demand_audit_task_error_mapper: Final[
    ErrorMapper[StartOnDemandAuditTaskErrorBody]
] = _StartOnDemandAuditTaskError()
