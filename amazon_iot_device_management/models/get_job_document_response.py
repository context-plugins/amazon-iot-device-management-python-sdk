from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetJobDocumentResponse(SdkBaseModel):
    document: Optional[str] = UNSET


class GetJobDocumentResponseDict(TypedDict):
    document: NotRequired[str]
