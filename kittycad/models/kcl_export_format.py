from typing import Literal, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from .base import KittyCadBaseModel


class SldprtData(KittyCadBaseModel):
    """Fallback unit for source without an explicit default length unit."""


class OptionSldprt(KittyCadBaseModel):
    """SolidWorks part (`.sldprt`). Requires `Export3d.kcl_source`."""

    default_length_unit: SldprtData

    type: Literal["sldprt"] = "sldprt"


KclExportFormat = RootModel[
    Annotated[Union[OptionSldprt,], Field(discriminator="type")]
]
