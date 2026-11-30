from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PathGetVertexUuids(KittyCadBaseModel):
    """The response from the `PathGetVertexUuids` command."""

    vertex_ids: List[Uuid]
