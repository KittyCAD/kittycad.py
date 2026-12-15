from typing import List, Optional

from ..models.anchor_location import AnchorLocation
from ..models.anchor_orientation import AnchorOrientation
from ..models.anchor_transform import AnchorTransform
from .base import KittyCadBaseModel


class AnchorCreateParams(KittyCadBaseModel):
    """Parameters for deriving and adjusting an anchor frame from part geometry."""

    location: AnchorLocation

    orientation: AnchorOrientation

    transforms: Optional[List[AnchorTransform]] = []
