from typing import List, Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.hole_section import HoleSection
from ..models.opening import Opening
from .base import KittyCadBaseModel


class Blind(KittyCadBaseModel):
    """"""

    opening: Opening

    profile: List[HoleSection]

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "blind" in data
            and isinstance(data["blind"], dict)
        ):
            return data["blind"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"blind": payload}


class Through(KittyCadBaseModel):
    """"""

    end_opening: Opening

    profile: List[HoleSection]

    start_opening: Opening

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "through" in data
            and isinstance(data["through"], dict)
        ):
            return data["through"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"through": payload}


Hole = RootModel[
    Union[
        Blind,
        Through,
    ]
]
