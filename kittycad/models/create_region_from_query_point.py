from typing import Dict

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class CreateRegionFromQueryPoint(KittyCadBaseModel):
    """The response from the 'CreateRegionFromQueryPoint'. The region should have an ID taken from the ID of the 'CreateRegionFromQueryPoint' modeling command."""

    region_mapping: Dict[str, Uuid]
