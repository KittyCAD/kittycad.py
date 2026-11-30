from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PathGetCurveUuid(KittyCadBaseModel):
    """The response from the `PathGetCurveUuid` command."""

    curve_id: Uuid
