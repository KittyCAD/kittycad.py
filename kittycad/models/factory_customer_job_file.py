from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryCustomerJobFile(KittyCadBaseModel):
    """Minimized submitted-file metadata, without storage locations."""

    download_url: str

    file_name: str

    project_version_id: Optional[Uuid] = None
