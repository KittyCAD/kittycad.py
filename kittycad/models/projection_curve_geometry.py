from typing import List, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.point2d import Point2d
from ..models.winding import Winding
from .base import KittyCadBaseModel


class OptionLine(KittyCadBaseModel):
    """Bounded line segment."""

    end: Point2d

    start: Point2d

    type: Literal["line"] = "line"


class OptionCircularArc(KittyCadBaseModel):
    """Bounded circular arc."""

    end_angle: float

    origin: Point2d

    radius: float

    start_angle: float

    type: Literal["circular_arc"] = "circular_arc"

    winding: Optional[Winding] = "counterclockwise"  # type: ignore[assignment]


class OptionNurbs(KittyCadBaseModel):
    """Bounded NURBS curve."""

    control_points: List[Point2d]

    knot_vector: List[float]

    order: int

    type: Literal["nurbs"] = "nurbs"

    weights: Optional[List[float]] = None


ProjectionCurveGeometry = RootModel[
    Annotated[
        Union[
            OptionLine,
            OptionCircularArc,
            OptionNurbs,
        ],
        Field(discriminator="type"),
    ]
]
