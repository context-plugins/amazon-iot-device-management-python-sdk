from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateProvisioningTemplateVersionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateProvisioningTemplateVersionError:
    def map(self, status_code: int, content: bytes) -> CreateProvisioningTemplateVersionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_provisioning_template_version_error_mapper: Final[
    ErrorMapper[CreateProvisioningTemplateVersionErrorBody]
] = _CreateProvisioningTemplateVersionError()
