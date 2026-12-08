from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddThingsToThingGroupParamsVariantHeqjjq(SdkBaseModel):
    thing_group_names: list[str] = Field(alias="thingGroupNames")
    override_dynamic_groups: Optional[bool] = Field(default=UNSET, alias="overrideDynamicGroups")


class AddThingsToThingGroupParamsVariantHeqjjqDict(TypedDict):
    thing_group_names: list[str]
    override_dynamic_groups: NotRequired[bool]
