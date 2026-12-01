from typing import Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class OptionEdge(KittyCadBaseModel):
    """Projection of a BREP edge."""

    edge_id: Optional[Uuid] = None

    edge_index: int

    section_index: int

    type: Literal["edge"] = "edge"


class OptionSilhouette(KittyCadBaseModel):
    """View-dependent silhouette generated from a BREP face."""

    face_id: Optional[Uuid] = None

    face_index: int

    silhouette_index: int

    type: Literal["silhouette"] = "silhouette"


ProjectionCurveSource = RootModel[
    Annotated[
        Union[
            OptionEdge,
            OptionSilhouette,
        ],
        Field(discriminator="type"),
    ]
]
