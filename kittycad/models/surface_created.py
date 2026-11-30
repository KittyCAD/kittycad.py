from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SurfaceCreated(KittyCadBaseModel):
    """Details of a surface that was created under some body."""

    from_segments: List[Uuid]

    id: Uuid

    primitive_face_index: int
