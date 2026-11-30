from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class CreatePlanarSurface(KittyCadBaseModel):
    """The response from the 'CreatePlanarSurface'."""

    surfaces: List[Uuid]
