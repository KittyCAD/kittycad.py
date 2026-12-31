from typing import List

from ..models.face_map import FaceMap
from ..models.features import Features
from .base import KittyCadBaseModel


class FeatureReport(KittyCadBaseModel):
    """In a serialized report, lengths are in meters and angles are in radians."""

    faces: List[FaceMap]

    features: Features
