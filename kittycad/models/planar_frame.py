from ..models.point3d import Point3d
from .base import KittyCadBaseModel


class PlanarFrame(KittyCadBaseModel):
    """An oriented planar coordinate frame in model space.

    The axes must be finite, orthogonal unit vectors. The right-handed normal is `x_axis × y_axis`. A world point `p` has planar coordinates `(dot(p - origin, x_axis), dot(p - origin, y_axis))`."""

    origin: Point3d

    x_axis: Point3d

    y_axis: Point3d
