from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

TransferCertificateErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _TransferCertificateError:
    def map(self, status_code: int, content: bytes) -> TransferCertificateErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


transfer_certificate_error_mapper: Final[ErrorMapper[TransferCertificateErrorBody]] = _TransferCertificateError()
