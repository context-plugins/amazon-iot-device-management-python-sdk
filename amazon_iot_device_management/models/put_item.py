from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutItem(SdkBaseModel):
    table_name: str = Field(alias="tableName")


class PutItemDict(TypedDict):
    table_name: str
