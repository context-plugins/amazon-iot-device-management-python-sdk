from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetJobDocumentErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetJobDocumentError:
    def map(self, status_code: int, content: bytes) -> GetJobDocumentErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_job_document_error_mapper: Final[ErrorMapper[GetJobDocumentErrorBody]] = _GetJobDocumentError()
