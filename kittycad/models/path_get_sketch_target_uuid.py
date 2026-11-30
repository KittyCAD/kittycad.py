from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PathGetSketchTargetUuid(KittyCadBaseModel):
    """The response from the `PathGetSketchTargetUuid` command."""

    target_id: Optional[Uuid] = None
