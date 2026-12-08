from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteAuthorizerErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAuthorizerError:
    def map(self, status_code: int, content: bytes) -> DeleteAuthorizerErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_authorizer_error_mapper: Final[ErrorMapper[DeleteAuthorizerErrorBody]] = _DeleteAuthorizerError()
