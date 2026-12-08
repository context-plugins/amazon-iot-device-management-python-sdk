from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.index_status_describe_index_response import IndexStatusDescribeIndexResponseOrStr


class DescribeIndexResponse(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    index_status: Optional[IndexStatusDescribeIndexResponseOrStr] = Field(default=UNSET, alias="indexStatus")
    schema_value: Optional[str] = Field(default=UNSET, alias="schema")


class DescribeIndexResponseDict(TypedDict):
    index_name: NotRequired[str]
    index_status: NotRequired[IndexStatusDescribeIndexResponseOrStr]
    schema_value: NotRequired[str]
