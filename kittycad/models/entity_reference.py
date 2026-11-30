from typing import List, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.primitive_topology_fallback import PrimitiveTopologyFallback
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class OptionAnnotation(KittyCadBaseModel):
    """A uuid referencing an annotation."""

    annotation_id: Uuid

    type: Literal["annotation"] = "annotation"


class OptionPlane(KittyCadBaseModel):
    """A uuid referencing a plane."""

    plane_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["plane"] = "plane"


class OptionFace(KittyCadBaseModel):
    """A uuid referencing a face."""

    face_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["face"] = "face"


class OptionEdge(KittyCadBaseModel):
    """A collection of ids that uniquely identify an edge."""

    end_faces: Optional[List[Uuid]] = None

    index: Optional[int] = None

    side_faces: List[Uuid]

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["edge"] = "edge"


class OptionVertex(KittyCadBaseModel):
    """A collection of ids that uniquely identify an vertex."""

    index: Optional[int] = None

    side_faces: List[Uuid]

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["vertex"] = "vertex"


class OptionSolid2d(KittyCadBaseModel):
    """A uuid referencing a solid2d (profile)."""

    solid2d_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["solid2d"] = "solid2d"


class OptionSolid3d(KittyCadBaseModel):
    """A uuid referencing a solid3d (body)."""

    solid3d_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["solid3d"] = "solid3d"


class OptionHelix(KittyCadBaseModel):
    """A uuid referencing a helix."""

    helix_id: Uuid

    type: Literal["helix"] = "helix"


class OptionSolid2dEdge(KittyCadBaseModel):
    """A uuid referencing an edge on a solid2d (profile) - used for raw sketch/profile edges. This is distinct from the face-based Edge reference which is used for BRep/swept body edges."""

    edge_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["solid2d_edge"] = "solid2d_edge"


class OptionSegment(KittyCadBaseModel):
    """A single segment (curve) within a path."""

    path_id: Uuid

    segment_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["segment"] = "segment"


class OptionRegion(KittyCadBaseModel):
    """A closed sketch region/profile area."""

    region_id: Uuid

    topology_fallback: Optional[PrimitiveTopologyFallback] = None

    type: Literal["region"] = "region"


EntityReference = RootModel[
    Annotated[
        Union[
            OptionAnnotation,
            OptionPlane,
            OptionFace,
            OptionEdge,
            OptionVertex,
            OptionSolid2d,
            OptionSolid3d,
            OptionHelix,
            OptionSolid2dEdge,
            OptionSegment,
            OptionRegion,
        ],
        Field(discriminator="type"),
    ]
]
