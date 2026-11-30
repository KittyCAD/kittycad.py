from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SideFace(KittyCadBaseModel):
    """IDs for a side face, extruded from the path of some sketch/2D shape."""

    face_id: Uuid

    path_id: Uuid
