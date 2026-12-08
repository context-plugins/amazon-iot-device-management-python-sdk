from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TransferData(SdkBaseModel):
    """Data used to transfer a certificate to an Amazon Web Services account."""

    transfer_message: Optional[str] = Field(default=UNSET, alias="transferMessage")
    reject_reason: Optional[str] = Field(default=UNSET, alias="rejectReason")
    transfer_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="transferDate")
    accept_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="acceptDate")
    reject_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="rejectDate")


class TransferDataDict(TypedDict):
    transfer_message: NotRequired[str]
    reject_reason: NotRequired[str]
    transfer_date: NotRequired[RFC3339DateTime]
    accept_date: NotRequired[RFC3339DateTime]
    reject_date: NotRequired[RFC3339DateTime]
