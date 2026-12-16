from typing import Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.curve_location import CurveLocation
from ..models.surface_location import SurfaceLocation
from ..models.uuid import Uuid
from ..models.which_edge import WhichEdge
from .base import KittyCadBaseModel


class Face(KittyCadBaseModel):
    """A specific location on a specific face."""

    face_id: Uuid

    location: SurfaceLocation

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if isinstance(data, dict) and "face" in data and isinstance(data["face"], dict):
            return data["face"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"face": payload}


class Edge(KittyCadBaseModel):
    """A specific location on a specific edge. Useful for getting at a vertex."""

    location: CurveLocation

    which_edge: WhichEdge

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if isinstance(data, dict) and "edge" in data and isinstance(data["edge"], dict):
            return data["edge"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"edge": payload}


AnchorLocation = RootModel[
    Union[
        Face,
        Edge,
    ]
]
