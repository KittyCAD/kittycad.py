from typing import List

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ImportedGeometry(KittyCadBaseModel):
    """Data from importing the files"""

    id: Uuid

    value: List[str]
