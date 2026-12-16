from typing import Any, Dict, Union

from pydantic import RootModel, model_serializer, model_validator

from ..models.point3d import Point3d
from .base import KittyCadBaseModel


class FlipZ(KittyCadBaseModel):
    """Reverse the direction of the anchor's local Z axis."""

    flip_z: Dict[str, Any]


class RotateAboutX(KittyCadBaseModel):
    """Rotate about the anchor's local X axis."""

    degrees: float

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "rotate_about_x" in data
            and isinstance(data["rotate_about_x"], dict)
        ):
            return data["rotate_about_x"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"rotate_about_x": payload}


class RotateAboutY(KittyCadBaseModel):
    """Rotate about the anchor's local Y axis."""

    degrees: float

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "rotate_about_y" in data
            and isinstance(data["rotate_about_y"], dict)
        ):
            return data["rotate_about_y"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"rotate_about_y": payload}


class RotateAboutZ(KittyCadBaseModel):
    """Rotate about the anchor's local Z axis."""

    degrees: float

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "rotate_about_z" in data
            and isinstance(data["rotate_about_z"], dict)
        ):
            return data["rotate_about_z"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"rotate_about_z": payload}


class Translate(KittyCadBaseModel):
    """Translate the anchor in its local coordinate system."""

    vector: Point3d

    @model_validator(mode="before")
    @classmethod
    def _unwrap(cls, data):

        if (
            isinstance(data, dict)
            and "translate" in data
            and isinstance(data["translate"], dict)
        ):
            return data["translate"]

        return data

    @model_serializer(mode="wrap")
    def _wrap(self, handler):

        payload = handler(self)

        return {"translate": payload}


AnchorTransform = RootModel[
    Union[
        FlipZ,
        RotateAboutX,
        RotateAboutY,
        RotateAboutZ,
        Translate,
    ]
]
