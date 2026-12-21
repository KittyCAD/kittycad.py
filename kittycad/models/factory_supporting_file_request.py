from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactorySupportingFileRequest(KittyCadBaseModel):
    """"""

    path: str

    project_version_id: Optional[Uuid] = None
