from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListAuditSuppressionsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListAuditSuppressionsError:
    def map(self, status_code: int, content: bytes) -> ListAuditSuppressionsErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_audit_suppressions_error_mapper: Final[ErrorMapper[ListAuditSuppressionsErrorBody]] = _ListAuditSuppressionsError()
