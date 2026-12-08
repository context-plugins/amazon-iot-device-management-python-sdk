from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeAccountAuditConfigurationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountAuditConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountAuditConfigurationErrorBody:
        match status_code:
            case 480 | 481:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_account_audit_configuration_error_mapper: Final[
    ErrorMapper[DescribeAccountAuditConfigurationErrorBody]
] = _DescribeAccountAuditConfigurationError()
