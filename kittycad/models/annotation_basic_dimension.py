from typing import Optional

from ..models.annotation_mbd_basic_dimension import AnnotationMbdBasicDimension
from ..models.annotation_mbd_leader_position import AnnotationMbdLeaderPosition
from ..models.edge_specifier import EdgeSpecifier
from ..models.point2d import Point2d
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class AnnotationBasicDimension(KittyCadBaseModel):
    """Parameters for defining an MBD Basic Dimension Annotation state which is measured between two positions in 3D"""

    arrow_scale: Optional[float] = 1.0

    dimension: AnnotationMbdBasicDimension

    font_point_size: int

    font_scale: float

    from_edge_reference: Optional[EdgeSpecifier] = None

    from_entity_id: Optional[Uuid] = None

    from_entity_leader_pos: Optional[AnnotationMbdLeaderPosition] = None

    from_entity_pos: Optional[Point2d] = None

    offset: Point2d

    plane_id: Uuid

    precision: int

    prefix: Optional[str] = None

    suffix: Optional[str] = None

    to_edge_reference: Optional[EdgeSpecifier] = None

    to_entity_id: Optional[Uuid] = None

    to_entity_leader_pos: Optional[AnnotationMbdLeaderPosition] = None

    to_entity_pos: Optional[Point2d] = None
