from typing import Any, Dict, Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.annotation_mbd_dimension_cut_type import AnnotationMbdDimensionCutType
from ..models.point2d import Point2d
from .base import KittyCadBaseModel


class NormalizedPos(KittyCadBaseModel):
    """Normalized position within the entity to position the annotation leader from"""

    pos: Point2d

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "normalized_pos" in data
            and isinstance(data["normalized_pos"], dict)
        ):
            return data["normalized_pos"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"normalized_pos": payload}


class Centroid(KittyCadBaseModel):
    """Geometric Center of the entity (such as on the center axis for a cylinder)"""

    centroid: Dict[str, Any]


class StepFrom(KittyCadBaseModel):
    """Used in dimension measurements for the to_entity_leader_pos field. Determines the position using the previous \"from\" position stepped back (projected) onto the planar entity (via planar projection or vector dot product)"""

    step_from: Dict[str, Any]


class CutDepthFrom(KittyCadBaseModel):
    """Measures the dimension from the given \"from\" face position and the deepest cut (cut depth)"""

    cut_type: AnnotationMbdDimensionCutType

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "cut_depth_from" in data
            and isinstance(data["cut_depth_from"], dict)
        ):
            return data["cut_depth_from"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"cut_depth_from": payload}


class AngleFrom(KittyCadBaseModel):
    """Measures the Angle dimension from the given \"from\" face Currently requires both faces to be planar and non-parallel Note use a negative Y offset within the AnnotationBasicDimension to request an exterior angle measurement, otherwise the interior angle is measured."""

    angle_from: Dict[str, Any]


class Auto(KittyCadBaseModel):
    """Used in dimension measurements for the to_entity_leader_pos field. Automatically determines which type of leader position to use. If the entity is planar and this is a to_entity_leader_pos dimension field, then StepFrom is used. If the entity is circular or cylindrical, Centroid is used. If the entity is a linear edge NormalizedPos { 0.5, N/A } is used If no other cases apply, then NormalizedPos { 0.5, 0.5 } is used"""

    auto: Dict[str, Any]


AnnotationMbdLeaderPosition = RootModel[
    Union[
        NormalizedPos,
        Centroid,
        StepFrom,
        CutDepthFrom,
        AngleFrom,
        Auto,
    ]
]
