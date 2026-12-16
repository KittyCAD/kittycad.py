from typing import List

from ..models.mate_target import MateTarget
from ..models.mate_type import MateType
from .base import KittyCadBaseModel


class Mate(KittyCadBaseModel):
    """A constraint between two anchors in an assembly definition."""

    mate_type: MateType

    targets: List[MateTarget]
