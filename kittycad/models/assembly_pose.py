from typing import Dict

from ..models.assembly_component_placement import AssemblyComponentPlacement
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class AssemblyPose(KittyCadBaseModel):
    """The placements of part instances within an assembly definition."""

    placements: Dict[str, AssemblyComponentPlacement]

    pose_id: Uuid
