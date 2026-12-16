from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class MateTarget(KittyCadBaseModel):
    """A reference to an anchor associated with a part instance."""

    anchor_id: Uuid

    part_instance_id: Uuid
