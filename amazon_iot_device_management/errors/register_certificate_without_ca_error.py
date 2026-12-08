from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RegisterCertificateWithoutCaErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _RegisterCertificateWithoutCaError:
    def map(self, status_code: int, content: bytes) -> RegisterCertificateWithoutCaErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


register_certificate_without_ca_error_mapper: Final[
    ErrorMapper[RegisterCertificateWithoutCaErrorBody]
] = _RegisterCertificateWithoutCaError()
