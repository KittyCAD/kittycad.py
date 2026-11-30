from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PathGetCurveUuidsForVertices(KittyCadBaseModel):
    """The response from the `PathGetCurveUuidsForVertices` command."""

    curve_ids: List[Uuid]
