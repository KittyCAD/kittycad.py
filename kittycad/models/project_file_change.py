from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ProjectFileChange(KittyCadBaseModel):
    """A file added, replaced, or removed in a saved project snapshot."""

    file_id: Optional[Uuid] = None

    relative_path: str

    sha256: Optional[str] = None
