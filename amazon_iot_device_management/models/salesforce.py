from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Salesforce(SdkBaseModel):
    token: str
    url: str


class SalesforceDict(TypedDict):
    token: str
    url: str
