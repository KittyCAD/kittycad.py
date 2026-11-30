from typing import List, Literal, Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class CreateProjectRequest(KittyCadBaseModel):
    """Request payload for creating or replacing a user-owned project."""

    category_ids: Optional[List[Uuid]] = []

    description: Optional[str] = ""

    entrypoint_path: Optional[str] = "main.kcl"

    library_id: Optional[Uuid] = None

    publication_status: Optional[Literal["private", "draft"]] = None

    title: str
