from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateRoleAliasErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateRoleAliasError:
    def map(self, status_code: int, content: bytes) -> UpdateRoleAliasErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_role_alias_error_mapper: Final[ErrorMapper[UpdateRoleAliasErrorBody]] = _UpdateRoleAliasError()
