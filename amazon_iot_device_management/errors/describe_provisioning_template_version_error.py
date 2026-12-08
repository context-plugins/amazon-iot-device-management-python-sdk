from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeProvisioningTemplateVersionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeProvisioningTemplateVersionError:
    def map(self, status_code: int, content: bytes) -> DescribeProvisioningTemplateVersionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_provisioning_template_version_error_mapper: Final[
    ErrorMapper[DescribeProvisioningTemplateVersionErrorBody]
] = _DescribeProvisioningTemplateVersionError()
