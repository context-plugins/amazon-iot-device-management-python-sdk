from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListCertificatesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListCertificatesError:
    def map(self, status_code: int, content: bytes) -> ListCertificatesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_certificates_error_mapper: Final[ErrorMapper[ListCertificatesErrorBody]] = _ListCertificatesError()
