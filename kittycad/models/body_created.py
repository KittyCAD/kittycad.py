from typing import List

from ..models.surface_created import SurfaceCreated
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BodyCreated(KittyCadBaseModel):
    """Details of a body that was created."""

    id: Uuid

    surfaces: List[SurfaceCreated]
