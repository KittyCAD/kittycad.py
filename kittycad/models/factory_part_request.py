from typing import List, Optional

from ..models.factory_supporting_file_request import FactorySupportingFileRequest
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryPartRequest(KittyCadBaseModel):
    """"""

    finish: str

    material: str

    notes: Optional[str] = None

    path: str

    project_version_id: Optional[Uuid] = None

    quantity: int

    supporting_files: Optional[List[FactorySupportingFileRequest]] = []
