from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SceneGetEntityIds(KittyCadBaseModel):
    """The response from the `SceneGetEntityIds` command."""

    entity_ids: List[List[Uuid]]
