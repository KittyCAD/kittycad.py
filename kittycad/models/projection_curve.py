from ..models.projection_curve_geometry import ProjectionCurveGeometry
from ..models.projection_curve_source import ProjectionCurveSource
from ..models.projection_curve_visibility import ProjectionCurveVisibility
from .base import KittyCadBaseModel


class ProjectionCurve(KittyCadBaseModel):
    """A projected curve with geometry, visibility, and source provenance."""

    geometry: ProjectionCurveGeometry

    segment_index: int

    source: ProjectionCurveSource

    visibility: ProjectionCurveVisibility
