from typing import List, Optional

from ..models.project_artifact import ProjectArtifact
from .base import KittyCadBaseModel


class ProjectArtifactResultsPage(KittyCadBaseModel):
    """A single page of results"""

    items: List[ProjectArtifact]

    next_page: Optional[str] = None
