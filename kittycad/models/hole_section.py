from typing import Any, Dict, Union

from pydantic import RootModel

from ..models.bottom import Bottom
from .base import KittyCadBaseModel


class HoleSection0(KittyCadBaseModel):
    """"""

    cylinder: Dict[str, Any]


class HoleSection1(KittyCadBaseModel):
    """Start and end follow the order of the hole profile."""

    cone: Dict[str, Any]


class HoleSection2(KittyCadBaseModel):
    """"""

    bottom: Bottom


HoleSection = RootModel[
    Union[
        HoleSection0,
        HoleSection1,
        HoleSection2,
    ]
]
