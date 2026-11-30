from typing import List, Optional

from ..models.side_face import SideFace
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ExtrudedFaceInfo(KittyCadBaseModel):
    """IDs for the extruded faces."""

    bottom: Optional[Uuid] = None

    sides: List[SideFace]

    top: Uuid
