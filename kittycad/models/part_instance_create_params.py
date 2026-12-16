from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PartInstanceCreateParams(KittyCadBaseModel):
    """A part instance to create as an immediate child of an assembly definition."""

    part_definition_id: Uuid

    part_instance_id: Uuid
