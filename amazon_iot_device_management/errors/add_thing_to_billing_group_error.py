from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddThingToBillingGroupErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _AddThingToBillingGroupError:
    def map(self, status_code: int, content: bytes) -> AddThingToBillingGroupErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_thing_to_billing_group_error_mapper: Final[
    ErrorMapper[AddThingToBillingGroupErrorBody]
] = _AddThingToBillingGroupError()
