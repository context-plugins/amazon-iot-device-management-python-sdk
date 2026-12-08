from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sigv4 import Sigv4, Sigv4Dict


class AuthModel(SdkBaseModel):
    sigv4: Optional[Sigv4] = UNSET


class AuthModelDict(TypedDict):
    sigv4: NotRequired[Sigv4Dict]
