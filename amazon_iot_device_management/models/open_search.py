from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpenSearch(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    endpoint: str
    index: str
    type_: str = Field(alias="type")
    id: str


class OpenSearchDict(TypedDict):
    role_arn: str
    endpoint: str
    index: str
    type_: str
    id: str
