from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_parameter import DocumentParameter, DocumentParameterDict


class DescribeManagedJobTemplateResponse(SdkBaseModel):
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    description: Optional[str] = UNSET
    template_version: Optional[str] = Field(default=UNSET, alias="templateVersion")
    environments: Optional[list[str]] = UNSET
    document_parameters: Optional[list[DocumentParameter]] = Field(default=UNSET, alias="documentParameters")
    document: Optional[str] = UNSET


class DescribeManagedJobTemplateResponseDict(TypedDict):
    template_name: NotRequired[str]
    template_arn: NotRequired[str]
    description: NotRequired[str]
    template_version: NotRequired[str]
    environments: NotRequired[list[str]]
    document_parameters: NotRequired[list[DocumentParameterDict]]
    document: NotRequired[str]
