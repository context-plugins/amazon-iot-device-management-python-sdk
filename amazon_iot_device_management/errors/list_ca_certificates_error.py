from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListCaCertificatesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListCaCertificatesError:
    def map(self, status_code: int, content: bytes) -> ListCaCertificatesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_ca_certificates_error_mapper: Final[ErrorMapper[ListCaCertificatesErrorBody]] = _ListCaCertificatesError()
