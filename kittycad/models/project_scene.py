from typing import Any, Dict

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class ProjectScene(KittyCadBaseModel):
    """Immutable artifacts for displaying the saved entrypoint without a live modeling session."""

    artifact_graph_id: Uuid

    filenames: Dict[str, Any]

    glb_artifact_id: Uuid

    graph_schema_version: int

    kcl_lib_version: str

    version_id: Uuid
