from ..models.simulation_permission import SimulationPermission
from .base import KittyCadBaseModel


class SimulationPermissionSettings(KittyCadBaseModel):
    """Saved permission for Zookeeper simulations across the user's projects."""

    permission: SimulationPermission

    version: int
