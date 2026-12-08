from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp_with_value import TimestampWithValue, TimestampWithValueDict
from .timestream_dimension import TimestreamDimension, TimestreamDimensionDict


class Timestream(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    database_name: str = Field(alias="databaseName")
    table_name: str = Field(alias="tableName")
    dimensions: list[TimestreamDimension]
    timestamp: Optional[TimestampWithValue] = UNSET


class TimestreamDict(TypedDict):
    role_arn: str
    database_name: str
    table_name: str
    dimensions: list[TimestreamDimensionDict]
    timestamp: NotRequired[TimestampWithValueDict]
