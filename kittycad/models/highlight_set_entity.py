from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class HighlightSetEntity(KittyCadBaseModel):
    """The response from the `HighlightSetEntity` command."""

    entity_id: Optional[Uuid] = None

    sequence: Optional[int] = None
