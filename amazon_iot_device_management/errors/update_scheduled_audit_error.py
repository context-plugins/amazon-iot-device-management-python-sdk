from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateScheduledAuditErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateScheduledAuditError:
    def map(self, status_code: int, content: bytes) -> UpdateScheduledAuditErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_scheduled_audit_error_mapper: Final[ErrorMapper[UpdateScheduledAuditErrorBody]] = _UpdateScheduledAuditError()
