from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkTypedExtrasModel
from .audit_check_configuration import AuditCheckConfiguration, AuditCheckConfigurationDict


class AuditCheckConfigurations(SdkTypedExtrasModel):
    enabled: Optional[bool] = UNSET
    __pydantic_extra__: dict[str, AuditCheckConfiguration] = Field(init=False)


class AuditCheckConfigurationsDict(TypedDict, extra_items=AuditCheckConfigurationDict):  # type: ignore[call-arg, unused-ignore]
    enabled: NotRequired[bool]
