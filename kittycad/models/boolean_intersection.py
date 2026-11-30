from typing import List, Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BooleanIntersection(KittyCadBaseModel):
    """The response from the 'BooleanIntersection'."""

    any_intersections: Optional[bool] = None

    extra_solid_ids: Optional[List[Uuid]] = None
