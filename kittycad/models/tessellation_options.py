from typing import Optional

from ..models.tessellation_mode import TessellationMode
from .base import KittyCadBaseModel


class TessellationOptions(KittyCadBaseModel):
    """Controls mesh generation for mesh exports."""

    mode: Optional[TessellationMode] = "accurate"  # type: ignore[assignment]
