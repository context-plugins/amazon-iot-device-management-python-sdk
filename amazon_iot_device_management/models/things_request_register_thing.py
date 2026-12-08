from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingsRequestRegisterThing(SdkBaseModel):
    template_body: str = Field(alias="templateBody")
    """The provisioning template. See <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/provision-w-cert.html">Provisioning Devices That Have
    Device Certificates</a> for more information."""

    parameters: Optional[dict[str, str]] = UNSET
    """The parameters for provisioning a thing. See <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/provision-template.html">Provisioning Templates</a> for
    more information."""


class ThingsRequestRegisterThingDict(TypedDict):
    template_body: str
    parameters: NotRequired[dict[str, str]]
