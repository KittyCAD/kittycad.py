from typing import List, Optional

from ..models.annotation_mbd_tolerance_display import AnnotationMbdToleranceDisplay
from ..models.mbd_symbol import MbdSymbol
from .base import KittyCadBaseModel


class AnnotationMbdBasicDimension(KittyCadBaseModel):
    """Parameters for defining an MBD basic dimension"""

    dimension: Optional[float] = None

    override_text: Optional[str] = None

    symbol: Optional[MbdSymbol] = None

    tolerance: Optional[float] = None

    tolerance_display: Optional[AnnotationMbdToleranceDisplay] = "plus_minus"  # type: ignore[assignment]

    tolerances: Optional[List[float]] = None
