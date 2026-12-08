from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyPair(SdkBaseModel):
    """Describes a key pair."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    private_key: Optional[str] = Field(default=UNSET, alias="PrivateKey")


class KeyPairDict(TypedDict):
    public_key: NotRequired[str]
    private_key: NotRequired[str]
