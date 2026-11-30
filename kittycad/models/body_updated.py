from typing import List

from ..models.surface_created import SurfaceCreated
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BodyUpdated(KittyCadBaseModel):
    """Details of a body that was updated."""

    id: Uuid

    surfaces: List[SurfaceCreated]
