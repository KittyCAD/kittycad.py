from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class EdgeInfo(KittyCadBaseModel):
    """A list of faces for a specific edge."""

    edge_id: Uuid

    faces: List[Uuid]
