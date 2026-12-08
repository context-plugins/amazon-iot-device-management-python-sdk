from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedJobTemplateSummary(SdkBaseModel):
    """An object that contains information about the managed template."""

    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    description: Optional[str] = UNSET
    environments: Optional[list[str]] = UNSET
    template_version: Optional[str] = Field(default=UNSET, alias="templateVersion")


class ManagedJobTemplateSummaryDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    description: NotRequired[str]
    environments: NotRequired[list[str]]
    template_version: NotRequired[str]
