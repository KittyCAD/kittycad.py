from typing import Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.uuid import Uuid
from ..models.which_edge import WhichEdge
from .base import KittyCadBaseModel


class FaceNormal(KittyCadBaseModel):
    """Use the face normal at the point on the face closest to the anchor location."""

    entity_id: Uuid

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "face_normal" in data
            and isinstance(data["face_normal"], dict)
        ):
            return data["face_normal"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"face_normal": payload}


class EdgeDirection(KittyCadBaseModel):
    """Use the edge direction at the point on the edge closest to the anchor location."""

    which_edge: WhichEdge

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "edge_direction" in data
            and isinstance(data["edge_direction"], dict)
        ):
            return data["edge_direction"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"edge_direction": payload}


AnchorOrientation = RootModel[
    Union[
        FaceNormal,
        EdgeDirection,
    ]
]
