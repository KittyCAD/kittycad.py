from typing import List, Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ComplementaryEdges(KittyCadBaseModel):
    """Struct to contain the edge information of a wall of an extrude/rotate/loft/sweep."""

    adjacent_ids: List[Uuid]

    opposite_id: Optional[Uuid] = None
