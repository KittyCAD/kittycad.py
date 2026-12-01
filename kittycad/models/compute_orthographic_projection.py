from typing import List

from ..models.projection_curve import ProjectionCurve
from .base import KittyCadBaseModel


class ComputeOrthographicProjection(KittyCadBaseModel):
    """The response from the `ComputeOrthographicProjection` command."""

    curves: List[ProjectionCurve]
