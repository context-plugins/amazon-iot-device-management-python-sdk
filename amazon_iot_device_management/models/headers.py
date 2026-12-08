from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel


class Headers(SdkTypedExtrasModel):
    __pydantic_extra__: dict[str, str] = Field(init=False)


class HeadersDict(TypedDict, extra_items=str):  # type: ignore[call-arg, unused-ignore]
    pass
