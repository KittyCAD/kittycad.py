from typing import List, Union

from pydantic import RootModel, model_serializer, model_validator

from .base import KittyCadBaseModel


class Flat(KittyCadBaseModel):
    """"""

    face_id: int

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if isinstance(data, dict) and "flat" in data and isinstance(data["flat"], dict):
            return data["flat"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"flat": payload}


class Conical(KittyCadBaseModel):
    """"""

    face_ids: List[int]

    point_angle: float

    start_radius: float

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "conical" in data
            and isinstance(data["conical"], dict)
        ):
            return data["conical"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"conical": payload}


Bottom = RootModel[
    Union[
        Flat,
        Conical,
    ]
]
