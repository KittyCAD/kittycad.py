from typing import Optional

from .base import KittyCadBaseModel


class RenameProjectLibraryRequest(KittyCadBaseModel):
    """Request to update a cloud project library."""

    description: Optional[str] = None

    expected_revision: str

    name: Optional[str] = None
