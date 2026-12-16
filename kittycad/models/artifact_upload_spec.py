from typing import Any, Optional

from .base import KittyCadBaseModel


class ArtifactUploadSpec(KittyCadBaseModel):
    """Metadata for one uploaded output. Names identify matching multipart filenames."""

    content_type: str

    kind: str

    metadata: Optional[Any] = {}  # type: ignore[assignment]

    name: str
