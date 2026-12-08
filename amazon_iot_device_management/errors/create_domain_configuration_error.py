from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateDomainConfigurationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateDomainConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateDomainConfigurationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_domain_configuration_error_mapper: Final[
    ErrorMapper[CreateDomainConfigurationErrorBody]
] = _CreateDomainConfigurationError()
