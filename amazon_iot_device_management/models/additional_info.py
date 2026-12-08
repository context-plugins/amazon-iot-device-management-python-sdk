from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class AdditionalInfo(SdkTypedExtrasModel):
    __pydantic_extra__: dict[str, str] = Field(init=False)


class AdditionalInfoDict(TypedDict, extra_items=str):  # type: ignore[call-arg, unused-ignore]
    pass
