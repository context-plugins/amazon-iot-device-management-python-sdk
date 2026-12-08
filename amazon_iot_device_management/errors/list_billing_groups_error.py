from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListBillingGroupsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListBillingGroupsError:
    def map(self, status_code: int, content: bytes) -> ListBillingGroupsErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_billing_groups_error_mapper: Final[ErrorMapper[ListBillingGroupsErrorBody]] = _ListBillingGroupsError()
