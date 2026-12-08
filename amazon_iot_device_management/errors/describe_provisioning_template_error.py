from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeProvisioningTemplateErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeProvisioningTemplateError:
    def map(self, status_code: int, content: bytes) -> DescribeProvisioningTemplateErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_provisioning_template_error_mapper: Final[
    ErrorMapper[DescribeProvisioningTemplateErrorBody]
] = _DescribeProvisioningTemplateError()
