from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class Solid3dGetAllOppositeEdges(KittyCadBaseModel):
    """The response from the `Solid3dGetAllOppositeEdges` command."""

    edges: List[Uuid]
