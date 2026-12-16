from typing import Any, Dict

from ..models.point3d import Point3d
from .base import KittyCadBaseModel


class AssemblyComponentPlacement(KittyCadBaseModel):
    """The placement of a part instance in the assembly's coordinate system. Apply the rotation to a point in the part instance's coordinate system, **then** add the translation. The result is the point in the assembly's coordinate system.

    Used for starting poses and poses returned by the solver."""

    rotation: Dict[str, Any]

    translation: Point3d
