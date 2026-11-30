from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class MouseClick(KittyCadBaseModel):
    """The response from the `MouseClick` command."""

    entities_modified: List[Uuid]

    entities_selected: List[Uuid]
