from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeScheduledAuditErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeScheduledAuditError:
    def map(self, status_code: int, content: bytes) -> DescribeScheduledAuditErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_scheduled_audit_error_mapper: Final[
    ErrorMapper[DescribeScheduledAuditErrorBody]
] = _DescribeScheduledAuditError()
