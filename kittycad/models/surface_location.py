from typing import Union

from pydantic import RootModel, model_serializer, model_validator

from .base import KittyCadBaseModel


class Param(KittyCadBaseModel):
    """Location on the parametric representation of the surface."""

    u: float

    v: float

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "param" in data
            and isinstance(data["param"], dict)
        ):
            return data["param"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"param": payload}


SurfaceLocation = RootModel[Union[Param,]]
