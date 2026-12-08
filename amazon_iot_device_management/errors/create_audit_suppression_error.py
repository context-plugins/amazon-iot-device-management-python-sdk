from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateAuditSuppressionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateAuditSuppressionError:
    def map(self, status_code: int, content: bytes) -> CreateAuditSuppressionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_audit_suppression_error_mapper: Final[
    ErrorMapper[CreateAuditSuppressionErrorBody]
] = _CreateAuditSuppressionError()
