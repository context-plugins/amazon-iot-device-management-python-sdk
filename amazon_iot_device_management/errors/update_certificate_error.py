from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateCertificateErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateCertificateError:
    def map(self, status_code: int, content: bytes) -> UpdateCertificateErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_certificate_error_mapper: Final[ErrorMapper[UpdateCertificateErrorBody]] = _UpdateCertificateError()
