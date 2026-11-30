from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SelectWithPoint(KittyCadBaseModel):
    """The response from the `SelectWithPoint` command."""

    entity_id: Optional[Uuid] = None
