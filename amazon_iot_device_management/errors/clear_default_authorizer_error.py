from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ClearDefaultAuthorizerErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ClearDefaultAuthorizerError:
    def map(self, status_code: int, content: bytes) -> ClearDefaultAuthorizerErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


clear_default_authorizer_error_mapper: Final[
    ErrorMapper[ClearDefaultAuthorizerErrorBody]
] = _ClearDefaultAuthorizerError()
