from typing import Dict

from ..models.hole import Hole
from .base import KittyCadBaseModel


class Features(KittyCadBaseModel):
    """Geometric features detected on a part."""

    holes: Dict[str, Hole]
