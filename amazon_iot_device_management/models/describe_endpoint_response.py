from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEndpointResponse(SdkBaseModel):
    """The output from the DescribeEndpoint operation."""

    endpoint_address: Optional[str] = Field(default=UNSET, alias="endpointAddress")


class DescribeEndpointResponseDict(TypedDict):
    endpoint_address: NotRequired[str]
