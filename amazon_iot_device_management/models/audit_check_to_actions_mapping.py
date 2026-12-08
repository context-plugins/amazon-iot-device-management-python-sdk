from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class AuditCheckToActionsMapping(SdkTypedExtrasModel):
    __pydantic_extra__: dict[str, list[str]] = Field(init=False)


class AuditCheckToActionsMappingDict(TypedDict, extra_items=list[str]):  # type: ignore[call-arg, unused-ignore]
    pass
