from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingConnectivityIndexingModeThingIndexingConfiguration(str, Enum):
    """<p>Thing connectivity indexing mode. Valid values are: </p> <ul> <li> <p>STATUS – Your thing index contains
    connectivity status. To enable thing connectivity indexing, <i>thingIndexMode</i> must not be set to OFF.</p> </li>
    <li> <p>OFF - Thing connectivity status indexing is disabled.</p> </li> </ul>"""

    OFF = "OFF"
    STATUS = "STATUS"

    __str__ = str.__str__


ThingConnectivityIndexingModeThingIndexingConfigurationOrStr: TypeAlias = Annotated[
    ThingConnectivityIndexingModeThingIndexingConfiguration | str,
    open_enum_validator(ThingConnectivityIndexingModeThingIndexingConfiguration),
]
