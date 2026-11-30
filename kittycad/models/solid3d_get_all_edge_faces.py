from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class Solid3dGetAllEdgeFaces(KittyCadBaseModel):
    """The response from the `Solid3dGetAllEdgeFaces` command."""

    faces: List[Uuid]
