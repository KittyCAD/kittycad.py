from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ClosestEdge(KittyCadBaseModel):
    """The response from the 'ClosestEdge'."""

    edge_id: Optional[Uuid] = None
