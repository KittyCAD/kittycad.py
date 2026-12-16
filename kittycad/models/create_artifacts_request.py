from typing import List

from ..models.artifact_upload_spec import ArtifactUploadSpec
from .base import KittyCadBaseModel


class CreateArtifactsRequest(KittyCadBaseModel):
    """Publish one or more outputs atomically. Provenance is assigned by the server."""

    artifacts: List[ArtifactUploadSpec]
