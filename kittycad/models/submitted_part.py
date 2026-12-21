from typing import List, Optional

from ..models.supporting_file import SupportingFile
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SubmittedPart(KittyCadBaseModel):
    """"""

    dependencies: List[str]

    finish: str

    material: str

    notes: Optional[str] = None

    path: str

    project_version_id: Uuid

    quantity: int

    supporting_files: List[SupportingFile]
