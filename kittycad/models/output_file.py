from typing import Optional

from .base import KittyCadBaseModel


class OutputFile(KittyCadBaseModel):
    """Output file contents."""

    contents: Optional[str] = None

    name: Optional[str] = ""
