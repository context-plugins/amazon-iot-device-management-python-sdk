from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListProvisioningTemplatesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListProvisioningTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListProvisioningTemplatesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_provisioning_templates_error_mapper: Final[
    ErrorMapper[ListProvisioningTemplatesErrorBody]
] = _ListProvisioningTemplatesError()
