import datetime
from typing import Any, Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ProjectArtifact(KittyCadBaseModel):
    """One immutable, version-owned output. Storage coordinates stay internal."""

    byte_size: int

    content_type: str

    created_at: datetime.datetime

    created_by: Optional[Uuid] = None

    id: Uuid

    kind: str

    metadata: Any

    name: str

    producer: str

    producer_version: Optional[str] = None

    project_id: Uuid

    sha256: str

    version_id: Uuid
