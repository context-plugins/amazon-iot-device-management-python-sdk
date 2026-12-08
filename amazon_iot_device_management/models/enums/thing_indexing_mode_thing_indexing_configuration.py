from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingIndexingModeThingIndexingConfiguration(str, Enum):
    """<p>Thing indexing mode. Valid values are:</p> <ul> <li> <p>REGISTRY – Your thing index contains registry data
    only.</p> </li> <li> <p>REGISTRY_AND_SHADOW - Your thing index contains registry and shadow data.</p> </li> <li>
    <p>OFF - Thing indexing is disabled.</p> </li> </ul>"""

    OFF = "OFF"
    REGISTRY = "REGISTRY"
    REGISTRY_AND_SHADOW = "REGISTRY_AND_SHADOW"

    __str__ = str.__str__


ThingIndexingModeThingIndexingConfigurationOrStr: TypeAlias = Annotated[
    ThingIndexingModeThingIndexingConfiguration | str, open_enum_validator(ThingIndexingModeThingIndexingConfiguration)
]
