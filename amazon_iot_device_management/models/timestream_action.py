from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp_with_value import TimestampWithValue, TimestampWithValueDict
from .timestream_dimension import TimestreamDimension, TimestreamDimensionDict


class TimestreamAction(SdkBaseModel):
    """The Timestream rule action writes attributes (measures) from an MQTT message into an Amazon Timestream table. For
    more information, see the <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/timestream-rule-action.html">Timestream</a> topic rule
    action documentation."""

    role_arn: str = Field(alias="roleArn")
    database_name: str = Field(alias="databaseName")
    table_name: str = Field(alias="tableName")
    dimensions: list[TimestreamDimension]
    timestamp: Optional[TimestampWithValue] = UNSET


class TimestreamActionDict(TypedDict):
    role_arn: str
    database_name: str
    table_name: str
    dimensions: list[TimestreamDimensionDict]
    timestamp: NotRequired[TimestampWithValueDict]
