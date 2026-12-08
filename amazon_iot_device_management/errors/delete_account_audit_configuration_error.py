from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteAccountAuditConfigurationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccountAuditConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteAccountAuditConfigurationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_account_audit_configuration_error_mapper: Final[
    ErrorMapper[DeleteAccountAuditConfigurationErrorBody]
] = _DeleteAccountAuditConfigurationError()
