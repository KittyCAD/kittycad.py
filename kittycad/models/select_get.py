from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SelectGet(KittyCadBaseModel):
    """The response from the `SelectGet` command."""

    entity_ids: List[Uuid]
