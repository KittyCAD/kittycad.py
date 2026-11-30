from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FaceEdgeInfo(KittyCadBaseModel):
    """Faces and edges id info (most used in identifying geometry in patterned and mirrored objects)."""

    edges: List[Uuid]

    faces: List[Uuid]

    object_id: Uuid
