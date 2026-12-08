from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetIndexingConfigurationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetIndexingConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetIndexingConfigurationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_indexing_configuration_error_mapper: Final[
    ErrorMapper[GetIndexingConfigurationErrorBody]
] = _GetIndexingConfigurationError()
