from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.dimension_type_variant_eljifm import DimensionTypeVariantEljifmOrStr


class DescribeDimensionResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    arn: Optional[str] = UNSET
    type_: Optional[DimensionTypeVariantEljifmOrStr] = Field(default=UNSET, alias="type")
    string_values: Optional[list[str]] = Field(default=UNSET, alias="stringValues")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class DescribeDimensionResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    type_: NotRequired[DimensionTypeVariantEljifmOrStr]
    string_values: NotRequired[list[str]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
