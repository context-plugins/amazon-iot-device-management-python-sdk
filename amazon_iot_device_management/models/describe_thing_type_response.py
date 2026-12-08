from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_type_metadata_variant_tdvgne import ThingTypeMetadataVariantTdvgne, ThingTypeMetadataVariantTdvgneDict
from .thing_type_properties_variant_oenqfn import ThingTypePropertiesVariantOenqfn, ThingTypePropertiesVariantOenqfnDict


class DescribeThingTypeResponse(SdkBaseModel):
    """The output for the DescribeThingType operation."""

    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    thing_type_id: Optional[str] = Field(default=UNSET, alias="thingTypeId")
    thing_type_arn: Optional[str] = Field(default=UNSET, alias="thingTypeArn")
    thing_type_properties: Optional[ThingTypePropertiesVariantOenqfn] = Field(
        default=UNSET, alias="thingTypeProperties"
    )
    thing_type_metadata: Optional[ThingTypeMetadataVariantTdvgne] = Field(default=UNSET, alias="thingTypeMetadata")


class DescribeThingTypeResponseDict(TypedDict):
    thing_type_name: NotRequired[str]
    thing_type_id: NotRequired[str]
    thing_type_arn: NotRequired[str]
    thing_type_properties: NotRequired[ThingTypePropertiesVariantOenqfnDict]
    thing_type_metadata: NotRequired[ThingTypeMetadataVariantTdvgneDict]
