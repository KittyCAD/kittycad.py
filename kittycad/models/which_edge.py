from typing import Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.edge_specifier import EdgeSpecifier
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class Specifier(KittyCadBaseModel):
    """Find the edge topologically, by reference to the body's faces. Recommended to use this over other variants."""

    specifier: EdgeSpecifier

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "specifier" in data
            and isinstance(data["specifier"], dict)
        ):
            return data["specifier"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"specifier": payload}


class Id(KittyCadBaseModel):
    """Find the edge by its ID. If possible, prefer Specifier."""

    edge_id: Uuid

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if isinstance(data, dict) and "id" in data and isinstance(data["id"], dict):
            return data["id"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"id": payload}


WhichEdge = RootModel[
    Union[
        Specifier,
        Id,
    ]
]
