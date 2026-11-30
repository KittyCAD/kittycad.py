from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class Solid3dGetPrevAdjacentEdge(KittyCadBaseModel):
    """The response from the `Solid3dGetPrevAdjacentEdge` command."""

    edge: Optional[Uuid] = None
