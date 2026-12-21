from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SupportingFile(KittyCadBaseModel):
    """"""

    path: str

    project_version_id: Uuid
