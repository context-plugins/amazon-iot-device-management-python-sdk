from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpenSearchAction(SdkBaseModel):
    """Describes an action that writes data to an Amazon OpenSearch Service domain."""

    role_arn: str = Field(alias="roleArn")
    endpoint: str
    index: str
    type_: str = Field(alias="type")
    id: str


class OpenSearchActionDict(TypedDict):
    role_arn: str
    endpoint: str
    index: str
    type_: str
    id: str
