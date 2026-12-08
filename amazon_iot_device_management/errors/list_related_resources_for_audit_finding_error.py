from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListRelatedResourcesForAuditFindingErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListRelatedResourcesForAuditFindingError:
    def map(self, status_code: int, content: bytes) -> ListRelatedResourcesForAuditFindingErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_related_resources_for_audit_finding_error_mapper: Final[
    ErrorMapper[ListRelatedResourcesForAuditFindingErrorBody]
] = _ListRelatedResourcesForAuditFindingError()
