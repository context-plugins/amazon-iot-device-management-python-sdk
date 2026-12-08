from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SalesforceAction(SdkBaseModel):
    """Describes an action to write a message to a Salesforce IoT Cloud Input Stream."""

    token: str
    url: str


class SalesforceActionDict(TypedDict):
    token: str
    url: str
