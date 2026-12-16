from typing import Any, Dict, Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.length_unit import LengthUnit
from .base import KittyCadBaseModel


class Spherical(KittyCadBaseModel):
    """Ball"""

    spherical: Dict[str, Any]


class Distance(KittyCadBaseModel):
    """The two anchors must be this Euclidean distance apart."""

    distance: LengthUnit

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "distance" in data
            and isinstance(data["distance"], dict)
        ):
            return data["distance"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"distance": payload}


class Revolute(KittyCadBaseModel):
    """Hinge"""

    revolute: Dict[str, Any]


class Cylindrical(KittyCadBaseModel):
    """Constrain the bodies to a single axis, while allowing them to rotate about and slide along that axis."""

    cylindrical: Dict[str, Any]


class Weld(KittyCadBaseModel):
    """Fixed, fastened"""

    weld: Dict[str, Any]


class Prismatic(KittyCadBaseModel):
    """Slider"""

    prismatic: Dict[str, Any]


class Universal(KittyCadBaseModel):
    """Hooke"""

    universal: Dict[str, Any]


class Planar(KittyCadBaseModel):
    """The normals of these planes must be parallel. The planes can still slide in X and Y directions, or rotate around their normal. 3 degrees of freedom."""

    planar: Dict[str, Any]


class PointOnPlane(KittyCadBaseModel):
    """One chosen point on the second body stays in a plane attached to the first. That point can slide within the plane, and the body can rotate freely around that point. 5 degrees of freedom."""

    point_on_plane: Dict[str, Any]


MateType = RootModel[
    Union[
        Spherical,
        Distance,
        Revolute,
        Cylindrical,
        Weld,
        Prismatic,
        Universal,
        Planar,
        PointOnPlane,
    ]
]
