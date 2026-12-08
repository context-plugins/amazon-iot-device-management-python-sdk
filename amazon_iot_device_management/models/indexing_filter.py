from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndexingFilter(SdkBaseModel):
    """Provides additional filters for specific data sources. Named shadow is the only data source that currently
    supports and requires a filter. To add named shadows to your fleet indexing configuration, set
    <code>namedShadowIndexingMode</code> to be <code>ON</code> and specify your shadow names in <code>filter</code>."""

    named_shadow_names: Optional[list[str]] = Field(default=UNSET, alias="namedShadowNames")


class IndexingFilterDict(TypedDict):
    named_shadow_names: NotRequired[list[str]]
