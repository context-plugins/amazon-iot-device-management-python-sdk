from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditCheckConfiguration(SdkBaseModel):
    """Which audit checks are enabled and disabled for this account."""

    enabled: Optional[bool] = UNSET


class AuditCheckConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
