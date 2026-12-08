from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AcceptCertificateTransferErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _AcceptCertificateTransferError:
    def map(self, status_code: int, content: bytes) -> AcceptCertificateTransferErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


accept_certificate_transfer_error_mapper: Final[
    ErrorMapper[AcceptCertificateTransferErrorBody]
] = _AcceptCertificateTransferError()
