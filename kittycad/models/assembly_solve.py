from ..models.assembly_pose import AssemblyPose
from ..models.assembly_solve_status import AssemblySolveStatus
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class AssemblySolve(KittyCadBaseModel):
    """The response from `AssemblySolve`."""

    pose: AssemblyPose

    pose_id_initial: Uuid

    status: AssemblySolveStatus
