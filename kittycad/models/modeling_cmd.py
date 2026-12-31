from typing import List, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.anchor_create_params import AnchorCreateParams
from ..models.angle import Angle
from ..models.annotation_options import AnnotationOptions
from ..models.annotation_type import AnnotationType
from ..models.assembly_pose import AssemblyPose
from ..models.blend_type import BlendType
from ..models.body_type import BodyType
from ..models.camera_drag_interaction_type import CameraDragInteractionType
from ..models.camera_movement import CameraMovement
from ..models.camera_view_state import CameraViewState
from ..models.color import Color
from ..models.component_transform import ComponentTransform
from ..models.compression_type import CompressionType
from ..models.cut_strategy import CutStrategy
from ..models.cut_type import CutType
from ..models.cut_type_v2 import CutTypeV2
from ..models.direction_type import DirectionType
from ..models.distance_type import DistanceType
from ..models.edge_cut_version import EdgeCutVersion
from ..models.edge_specifier import EdgeSpecifier
from ..models.entity_reference import EntityReference
from ..models.entity_type import EntityType
from ..models.export3d_format import Export3dFormat
from ..models.extrude_method import ExtrudeMethod
from ..models.extrude_reference import ExtrudeReference
from ..models.extruded_face_info import ExtrudedFaceInfo
from ..models.image_format import ImageFormat
from ..models.import_file import ImportFile
from ..models.input_format3d import InputFormat3d
from ..models.kcl_project import KclProject
from ..models.kcl_version import KclVersion
from ..models.length_unit import LengthUnit
from ..models.mate import Mate
from ..models.mate_target import MateTarget
from ..models.mirror_across import MirrorAcross
from ..models.modeling_cmd_id import ModelingCmdId
from ..models.opposite_for_angle import OppositeForAngle
from ..models.opposite_for_length_unit import OppositeForLengthUnit
from ..models.output_format2d import OutputFormat2d
from ..models.output_format3d import OutputFormat3d
from ..models.part_instance_create_params import PartInstanceCreateParams
from ..models.path_component_constraint_bound import PathComponentConstraintBound
from ..models.path_component_constraint_type import PathComponentConstraintType
from ..models.path_segment import PathSegment
from ..models.perspective_camera_parameters import PerspectiveCameraParameters
from ..models.planar_frame import PlanarFrame
from ..models.point2d import Point2d
from ..models.point3d import Point3d
from ..models.projection_hidden_line_mode import ProjectionHiddenLineMode
from ..models.region_version import RegionVersion
from ..models.relative_to import RelativeTo
from ..models.scene_selection_type import SceneSelectionType
from ..models.scene_tool_type import SceneToolType
from ..models.surface_edge_reference import SurfaceEdgeReference
from ..models.tolerance import Tolerance
from ..models.transform import Transform
from ..models.unit_area import UnitArea
from ..models.unit_density import UnitDensity
from ..models.unit_length import UnitLength
from ..models.unit_mass import UnitMass
from ..models.unit_volume import UnitVolume
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class OptionEngineUtilEvaluatePath(KittyCadBaseModel):
    """Evaluates the position of a path in one shot (engine utility for kcl executor)"""

    path_json: str

    t: float

    type: Literal["engine_util_evaluate_path"] = "engine_util_evaluate_path"


class OptionStartPath(KittyCadBaseModel):
    """Start a new path."""

    type: Literal["start_path"] = "start_path"


class OptionMovePathPen(KittyCadBaseModel):
    """Move the path's \"pen\". If you're in sketch mode, these coordinates are in the local coordinate system, not the world's coordinate system. For example, say you're sketching on the plane {x: (1,0,0), y: (0,1,0), origin: (0, 0, 50)}. In other words, the plane 50 units above the default XY plane. Then, moving the pen to (1, 1, 0) with this command uses local coordinates. So, it would move the pen to (1, 1, 50) in global coordinates."""

    path: ModelingCmdId

    to: Point3d

    type: Literal["move_path_pen"] = "move_path_pen"


class OptionExtendPath(KittyCadBaseModel):
    """Extend a path by adding a new segment which starts at the path's \"pen\". If no \"pen\" location has been set before (via `MovePen`), then the pen is at the origin."""

    label: Optional[str] = None

    path: ModelingCmdId

    segment: PathSegment

    type: Literal["extend_path"] = "extend_path"


class OptionExtrude(KittyCadBaseModel):
    """Command for extruding a solid 2d."""

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    direction: Optional[DirectionType] = None

    direction_reference: Optional[EdgeSpecifier] = None

    distance: LengthUnit

    draft_angle: Optional[Angle] = None

    extrude_method: Optional[ExtrudeMethod] = "merge"  # type: ignore[assignment]

    faces: Optional[ExtrudedFaceInfo] = None

    merge_coplanar_faces: Optional[bool] = None

    opposite: Optional[OppositeForLengthUnit] = "None"  # type: ignore[assignment]

    target: Optional[ModelingCmdId] = None

    target_reference: Optional[EdgeSpecifier] = None

    type: Literal["extrude"] = "extrude"


class OptionExtrudeToReference(KittyCadBaseModel):
    """Command for extruding a solid 2d to a reference geometry."""

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    extrude_method: Optional[ExtrudeMethod] = "merge"  # type: ignore[assignment]

    faces: Optional[ExtrudedFaceInfo] = None

    reference: ExtrudeReference

    target: Optional[ModelingCmdId] = None

    target_reference: Optional[EdgeSpecifier] = None

    type: Literal["extrude_to_reference"] = "extrude_to_reference"


class OptionTwistExtrude(KittyCadBaseModel):
    """Command for twist extruding a solid 2d."""

    angle_step_size: Optional[Angle] = {"unit": "degrees", "value": 15.0}  # type: ignore[assignment]

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    center_2d: Optional[Point2d] = {"x": 0.0, "y": 0.0}  # type: ignore[assignment]

    distance: LengthUnit

    faces: Optional[ExtrudedFaceInfo] = None

    target: ModelingCmdId

    tolerance: LengthUnit

    total_rotation_angle: Angle

    type: Literal["twist_extrude"] = "twist_extrude"


class OptionSweep(KittyCadBaseModel):
    """Extrude the object along a path."""

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    orient_profile_perpendicular: Optional[bool] = None

    projected_axis: Optional[DirectionType] = None

    relative_to: Optional[RelativeTo] = None

    sectional: bool

    target: ModelingCmdId

    tolerance: LengthUnit

    trajectory: ModelingCmdId

    translate_profile_to_path: Optional[bool] = None

    type: Literal["sweep"] = "sweep"

    version: Optional[int] = None


class OptionRevolve(KittyCadBaseModel):
    """Command for revolving a solid 2d."""

    angle: Angle

    axis: Point3d

    axis_is_2d: bool

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    opposite: Optional[OppositeForAngle] = "None"  # type: ignore[assignment]

    origin: Point3d

    target: ModelingCmdId

    tolerance: LengthUnit

    type: Literal["revolve"] = "revolve"


class OptionSolid3dShellFace(KittyCadBaseModel):
    """Command for shelling a solid3d face"""

    face_ids: List[Uuid]

    hollow: Optional[bool] = False

    object_id: Uuid

    shell_thickness: LengthUnit

    type: Literal["solid3d_shell_face"] = "solid3d_shell_face"


class OptionSolid3dJoin(KittyCadBaseModel):
    """Command for joining a Surface (non-manifold) body back to a Solid. All of the surfaces should already be contained within the body mated topologically. This operation should be the final step after a sequence of Solid modeling commands such as BooleanImprint, EntityDeleteChildren, Solid3dFlipFace If successful, the new body type will become \"Solid\"."""

    object_id: Uuid

    type: Literal["solid3d_join"] = "solid3d_join"


class OptionSolid3dMultiJoin(KittyCadBaseModel):
    """Command for joining multiple Surfaces (non-manifold) to a Solid."""

    object_ids: List[Uuid]

    tolerance: LengthUnit

    type: Literal["solid3d_multi_join"] = "solid3d_multi_join"


class OptionSurfaceBlend(KittyCadBaseModel):
    """Command for creating a blend between the edge of two given surfaces"""

    blend_type: Optional[BlendType] = "tangent"  # type: ignore[assignment]

    surfaces: List[SurfaceEdgeReference]

    type: Literal["surface_blend"] = "surface_blend"


class OptionSolid3dGetEdgeUuid(KittyCadBaseModel):
    """What is the UUID of this body's n-th edge?"""

    edge_index: int

    object_id: Uuid

    type: Literal["solid3d_get_edge_uuid"] = "solid3d_get_edge_uuid"


class OptionSolid3dGetFaceUuid(KittyCadBaseModel):
    """What is the UUID of this body's n-th face?"""

    face_index: int

    object_id: Uuid

    type: Literal["solid3d_get_face_uuid"] = "solid3d_get_face_uuid"


class OptionSolid3dGetBodyType(KittyCadBaseModel):
    """Retrieves the body type."""

    object_id: Uuid

    type: Literal["solid3d_get_body_type"] = "solid3d_get_body_type"


class OptionRevolveAboutEdge(KittyCadBaseModel):
    """Command for revolving a solid 2d about a brep edge"""

    angle: Angle

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    edge_id: Optional[Uuid] = None

    edge_reference: Optional[EdgeSpecifier] = None

    opposite: Optional[OppositeForAngle] = "None"  # type: ignore[assignment]

    target: ModelingCmdId

    tolerance: LengthUnit

    type: Literal["revolve_about_edge"] = "revolve_about_edge"


class OptionLoft(KittyCadBaseModel):
    """Command for lofting sections to create a solid"""

    base_curve_index: Optional[int] = None

    bez_approximate_rational: bool

    body_type: Optional[BodyType] = "solid"  # type: ignore[assignment]

    section_ids: List[Uuid]

    tolerance: LengthUnit

    type: Literal["loft"] = "loft"

    v_degree: int


class OptionClosePath(KittyCadBaseModel):
    """Closes a path, converting it to a 2D solid."""

    path_id: Uuid

    type: Literal["close_path"] = "close_path"


class OptionCameraDragStart(KittyCadBaseModel):
    """Camera drag started."""

    interaction: CameraDragInteractionType

    type: Literal["camera_drag_start"] = "camera_drag_start"

    window: Point2d


class OptionCameraDragMove(KittyCadBaseModel):
    """Camera drag continued."""

    interaction: CameraDragInteractionType

    sequence: Optional[int] = None

    type: Literal["camera_drag_move"] = "camera_drag_move"

    window: Point2d


class OptionCameraDragEnd(KittyCadBaseModel):
    """Camera drag ended"""

    interaction: CameraDragInteractionType

    type: Literal["camera_drag_end"] = "camera_drag_end"

    window: Point2d


class OptionDefaultCameraGetSettings(KittyCadBaseModel):
    """Gets the default camera's camera settings"""

    type: Literal["default_camera_get_settings"] = "default_camera_get_settings"


class OptionDefaultCameraGetView(KittyCadBaseModel):
    """Gets the default camera's view state"""

    type: Literal["default_camera_get_view"] = "default_camera_get_view"


class OptionDefaultCameraSetView(KittyCadBaseModel):
    """Sets the default camera's view state"""

    type: Literal["default_camera_set_view"] = "default_camera_set_view"

    view: CameraViewState


class OptionDefaultCameraLookAt(KittyCadBaseModel):
    """Change what the default camera is looking at."""

    center: Point3d

    sequence: Optional[int] = None

    type: Literal["default_camera_look_at"] = "default_camera_look_at"

    up: Point3d

    vantage: Point3d


class OptionDefaultCameraPerspectiveSettings(KittyCadBaseModel):
    """Change what the default camera is looking at."""

    center: Point3d

    fov_y: Optional[float] = None

    sequence: Optional[int] = None

    type: Literal["default_camera_perspective_settings"] = (
        "default_camera_perspective_settings"
    )

    up: Point3d

    vantage: Point3d

    z_far: Optional[float] = None

    z_near: Optional[float] = None


class OptionDefaultCameraZoom(KittyCadBaseModel):
    """Adjust zoom of the default camera."""

    magnitude: float

    type: Literal["default_camera_zoom"] = "default_camera_zoom"


class OptionExport2d(KittyCadBaseModel):
    """Export a sketch to a file."""

    entity_ids: List[Uuid]

    format: OutputFormat2d

    type: Literal["export2d"] = "export2d"


class OptionExport3d(KittyCadBaseModel):
    """Export the scene to a file.

    The response is a MsgPack-encoded message in a WebSocket binary frame."""

    compression: Optional[CompressionType] = None

    entity_ids: List[Uuid]

    format: Export3dFormat

    kcl_source: Optional[KclProject] = None

    type: Literal["export3d"] = "export3d"


class OptionExport(KittyCadBaseModel):
    """Export the scene to a file.

    The response is a MsgPack-encoded message in a WebSocket binary frame."""

    entity_ids: List[Uuid]

    format: OutputFormat3d

    kcl_source: Optional[KclProject] = None

    type: Literal["export"] = "export"


class OptionEntityGetParentId(KittyCadBaseModel):
    """What is this entity's parent?"""

    entity_id: Uuid

    type: Literal["entity_get_parent_id"] = "entity_get_parent_id"


class OptionEntityGetNumChildren(KittyCadBaseModel):
    """How many children does the entity have?"""

    entity_id: Uuid

    type: Literal["entity_get_num_children"] = "entity_get_num_children"


class OptionEntityGetChildUuid(KittyCadBaseModel):
    """What is the UUID of this entity's n-th child?"""

    child_index: int

    entity_id: Uuid

    type: Literal["entity_get_child_uuid"] = "entity_get_child_uuid"


class OptionEntityGetIndex(KittyCadBaseModel):
    """What is this entity's child index within its parent"""

    entity_id: Uuid

    type: Literal["entity_get_index"] = "entity_get_index"


class OptionEntityGetPrimitiveIndex(KittyCadBaseModel):
    """What is this edge or face entity's primitive index within its parent body's edges or faces array respectively"""

    entity_id: Uuid

    type: Literal["entity_get_primitive_index"] = "entity_get_primitive_index"


class OptionEntityDeleteChildren(KittyCadBaseModel):
    """Attempts to delete children entity from an entity. Note that this API may change the body type of certain entities from Solid to Surface."""

    child_entity_ids: List[Uuid]

    entity_id: Uuid

    type: Literal["entity_delete_children"] = "entity_delete_children"


class OptionEntityGetAllChildUuids(KittyCadBaseModel):
    """What are all UUIDs of this entity's children?"""

    entity_id: Uuid

    type: Literal["entity_get_all_child_uuids"] = "entity_get_all_child_uuids"


class OptionEntityGetSketchPaths(KittyCadBaseModel):
    """What are all UUIDs of all the paths sketched on top of this entity?"""

    entity_id: Uuid

    type: Literal["entity_get_sketch_paths"] = "entity_get_sketch_paths"


class OptionEntityGetDistance(KittyCadBaseModel):
    """What is the distance between these two entities?"""

    distance_type: DistanceType

    entity_id1: Uuid

    entity_id2: Uuid

    type: Literal["entity_get_distance"] = "entity_get_distance"


class OptionEdgeGetLength(KittyCadBaseModel):
    """What is the length of this edge?"""

    edge_id: Uuid

    type: Literal["edge_get_length"] = "edge_get_length"


class OptionEntityClone(KittyCadBaseModel):
    """Create a pattern using this entity by specifying the transform for each desired repetition. Transformations are performed in the following order (first applied to last applied): scale, rotate, translate."""

    entity_id: Uuid

    type: Literal["entity_clone"] = "entity_clone"


class OptionEntityLinearPatternTransform(KittyCadBaseModel):
    """Create a pattern using this entity by specifying the transform for each desired repetition. Transformations are performed in the following order (first applied to last applied): scale, rotate, translate."""

    entity_id: Uuid

    transform: Optional[List[Transform]] = []

    transforms: Optional[List[List[Transform]]] = []

    type: Literal["entity_linear_pattern_transform"] = "entity_linear_pattern_transform"


class OptionEntityLinearPattern(KittyCadBaseModel):
    """Create a linear pattern using this entity."""

    axis: Point3d

    entity_id: Uuid

    num_repetitions: int

    spacing: LengthUnit

    type: Literal["entity_linear_pattern"] = "entity_linear_pattern"


class OptionEntityCircularPattern(KittyCadBaseModel):
    """Create a circular pattern using this entity."""

    arc_degrees: float

    axis: Point3d

    center: Point3d

    entity_id: Uuid

    num_repetitions: int

    rotate_duplicates: bool

    type: Literal["entity_circular_pattern"] = "entity_circular_pattern"


class OptionEntityMakeHelix(KittyCadBaseModel):
    """Create a helix using the input cylinder and other specified parameters."""

    cylinder_id: Uuid

    is_clockwise: bool

    length: Optional[LengthUnit] = None

    revolutions: float

    start_angle: Optional[Angle] = {"unit": "degrees", "value": 0.0}  # type: ignore[assignment]

    type: Literal["entity_make_helix"] = "entity_make_helix"


class OptionEntityMakeHelixFromParams(KittyCadBaseModel):
    """Create a helix using the specified parameters."""

    axis: Point3d

    center: Point3d

    is_clockwise: bool

    length: LengthUnit

    radius: LengthUnit

    revolutions: float

    start_angle: Optional[Angle] = {"unit": "degrees", "value": 0.0}  # type: ignore[assignment]

    type: Literal["entity_make_helix_from_params"] = "entity_make_helix_from_params"


class OptionEntityMakeHelixFromEdge(KittyCadBaseModel):
    """Create a helix using the specified parameters."""

    edge_id: Optional[Uuid] = None

    edge_reference: Optional[EdgeSpecifier] = None

    is_clockwise: bool

    length: Optional[LengthUnit] = None

    radius: LengthUnit

    revolutions: float

    start_angle: Optional[Angle] = {"unit": "degrees", "value": 0.0}  # type: ignore[assignment]

    type: Literal["entity_make_helix_from_edge"] = "entity_make_helix_from_edge"


class OptionEntityMirrorAcross(KittyCadBaseModel):
    """Mirror the input entities over the specified axis, edge, or plane."""

    across: MirrorAcross

    ids: List[Uuid]

    type: Literal["entity_mirror_across"] = "entity_mirror_across"


class OptionEntityMirror(KittyCadBaseModel):
    """Mirror the input entities over the specified axis. Deprecated; please use `EntityMirrorAcross`"""

    axis: Point3d

    ids: List[Uuid]

    point: Point3d

    type: Literal["entity_mirror"] = "entity_mirror"


class OptionEntityMirrorAcrossEdge(KittyCadBaseModel):
    """Mirror the input entities over the specified edge. Deprecated; please use `EntityMirrorAcross`"""

    edge_id: Optional[Uuid] = None

    edge_reference: Optional[EdgeSpecifier] = None

    ids: List[Uuid]

    type: Literal["entity_mirror_across_edge"] = "entity_mirror_across_edge"


class OptionSelectWithPoint(KittyCadBaseModel):
    """Modifies the selection by simulating a \"mouse click\" at the given x,y window coordinate Returns ID of whatever was selected."""

    selected_at_window: Point2d

    selection_type: SceneSelectionType

    type: Literal["select_with_point"] = "select_with_point"


class OptionQueryEntityTypeWithPoint(KittyCadBaseModel):
    """Query the type of entity that was selected. E.g. if a face is selected the face id is returned, if an edge/vertex is selected then the face ids that uniquely define the edge/vertex are returned (typically two)."""

    selected_at_window: Point2d

    selection_type: SceneSelectionType

    type: Literal["query_entity_type_with_point"] = "query_entity_type_with_point"


class OptionQueryEntityType(KittyCadBaseModel):
    """Query the type of entity given its id. E.g. if a face is selected the face id is returned, if an edge/vertex is selected then the face ids that uniquely define the edge/vertex are returned (typically two)."""

    entity_id: Uuid

    type: Literal["query_entity_type"] = "query_entity_type"


class OptionSelectAdd(KittyCadBaseModel):
    """Adds one or more entities (by UUID) to the selection."""

    entities: List[Uuid]

    type: Literal["select_add"] = "select_add"


class OptionSelectRemove(KittyCadBaseModel):
    """Removes one or more entities (by UUID) from the selection."""

    entities: List[Uuid]

    type: Literal["select_remove"] = "select_remove"


class OptionSceneClearAll(KittyCadBaseModel):
    """Removes all of the Objects in the scene"""

    type: Literal["scene_clear_all"] = "scene_clear_all"


class OptionSelectReplace(KittyCadBaseModel):
    """Replaces current selection with these entities (by UUID)."""

    entities: List[Uuid]

    type: Literal["select_replace"] = "select_replace"


class OptionHighlightSetEntity(KittyCadBaseModel):
    """Changes the current highlighted entity to whichever one is at the given window coordinate. If there's no entity at this location, clears the highlight."""

    selected_at_window: Point2d

    sequence: Optional[int] = None

    type: Literal["highlight_set_entity"] = "highlight_set_entity"


class OptionHighlightSetEntities(KittyCadBaseModel):
    """Changes the current highlighted entity to these entities."""

    entities: List[Uuid]

    type: Literal["highlight_set_entities"] = "highlight_set_entities"


class OptionNewAnnotation(KittyCadBaseModel):
    """Create a new annotation"""

    annotation_type: AnnotationType

    clobber: bool

    options: AnnotationOptions

    type: Literal["new_annotation"] = "new_annotation"


class OptionUpdateAnnotation(KittyCadBaseModel):
    """Update an annotation"""

    annotation_id: Uuid

    options: AnnotationOptions

    type: Literal["update_annotation"] = "update_annotation"


class OptionEdgeLinesVisible(KittyCadBaseModel):
    """Changes visibility of scene-wide edge lines on brep solids"""

    hidden: bool

    type: Literal["edge_lines_visible"] = "edge_lines_visible"


class OptionObjectVisible(KittyCadBaseModel):
    """Hide or show an object"""

    hidden: bool

    object_id: Uuid

    type: Literal["object_visible"] = "object_visible"


class OptionObjectIsHidden(KittyCadBaseModel):
    """Query whether each object is hidden, preserving input order. Missing objects are reported as `no_such_object` in the response."""

    object_ids: List[Uuid]

    type: Literal["object_is_hidden"] = "object_is_hidden"


class OptionObjectBringToFront(KittyCadBaseModel):
    """Bring an object to the front of the scene"""

    object_id: Uuid

    type: Literal["object_bring_to_front"] = "object_bring_to_front"


class OptionObjectSetMaterialParamsPbr(KittyCadBaseModel):
    """Set the material properties of an object"""

    ambient_occlusion: float

    backface_color: Optional[Color] = None

    color: Color

    metalness: float

    object_id: Uuid

    roughness: float

    type: Literal["object_set_material_params_pbr"] = "object_set_material_params_pbr"


class OptionObjectSetName(KittyCadBaseModel):
    """Set the name of an object"""

    name: Optional[str] = None

    object_id: Uuid

    type: Literal["object_set_name"] = "object_set_name"


class OptionGetEntityType(KittyCadBaseModel):
    """What type of entity is this?"""

    entity_id: Uuid

    type: Literal["get_entity_type"] = "get_entity_type"


class OptionSolid3dGetAllEdgeFaces(KittyCadBaseModel):
    """Gets all faces which use the given edge."""

    edge_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_get_all_edge_faces"] = "solid3d_get_all_edge_faces"


class OptionSolid3dFlip(KittyCadBaseModel):
    """Flips (reverses) a brep that is \"inside-out\"."""

    object_id: Uuid

    type: Literal["solid3d_flip"] = "solid3d_flip"


class OptionSolid3dFlipFace(KittyCadBaseModel):
    """Flips (reverses) a face.  If the solid3d body type is \"Solid\", then body type will become non-manifold (\"Surface\")."""

    face_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_flip_face"] = "solid3d_flip_face"


class OptionSolid2dAddHole(KittyCadBaseModel):
    """Add a hole to a Solid2d object before extruding it."""

    hole_id: Uuid

    object_id: Uuid

    type: Literal["solid2d_add_hole"] = "solid2d_add_hole"


class OptionSolid3dGetAllOppositeEdges(KittyCadBaseModel):
    """Gets all edges which are opposite the given edge, across all possible faces."""

    along_vector: Optional[Point3d] = None

    edge_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_get_all_opposite_edges"] = "solid3d_get_all_opposite_edges"


class OptionSolid3dGetOppositeEdge(KittyCadBaseModel):
    """Gets the edge opposite the given edge, along the given face."""

    edge_id: Uuid

    face_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_get_opposite_edge"] = "solid3d_get_opposite_edge"


class OptionSolid3dGetNextAdjacentEdge(KittyCadBaseModel):
    """Gets the next adjacent edge for the given edge, along the given face."""

    edge_id: Uuid

    face_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_get_next_adjacent_edge"] = "solid3d_get_next_adjacent_edge"


class OptionSolid3dGetPrevAdjacentEdge(KittyCadBaseModel):
    """Gets the previous adjacent edge for the given edge, along the given face."""

    edge_id: Uuid

    face_id: Uuid

    object_id: Uuid

    type: Literal["solid3d_get_prev_adjacent_edge"] = "solid3d_get_prev_adjacent_edge"


class OptionSolid3dGetCommonEdge(KittyCadBaseModel):
    """Gets the shared edge between these two faces if it exists"""

    face_ids: List[Uuid]

    object_id: Uuid

    type: Literal["solid3d_get_common_edge"] = "solid3d_get_common_edge"


class OptionSolid3dFilletEdge(KittyCadBaseModel):
    """Fillets the given edge with the specified radius."""

    cut_type: Optional[CutType] = "fillet"  # type: ignore[assignment]

    edge_id: Optional[Uuid] = None

    edge_ids: Optional[List[Uuid]] = []

    edges_references: Optional[List[EdgeSpecifier]] = None

    extra_face_ids: Optional[List[Uuid]] = []

    object_id: Uuid

    radius: LengthUnit

    strategy: Optional[CutStrategy] = "automatic"  # type: ignore[assignment]

    tolerance: LengthUnit

    type: Literal["solid3d_fillet_edge"] = "solid3d_fillet_edge"

    use_legacy: Optional[bool] = None

    version: Optional[EdgeCutVersion] = None


class OptionSolid3dCutEdgeReferences(KittyCadBaseModel):
    """Cut the list of edge references with the given cut parameters"""

    cut_type: CutTypeV2

    edges_references: Optional[List[EdgeSpecifier]] = []

    extra_face_ids: Optional[List[Uuid]] = []

    object_id: Uuid

    strategy: Optional[CutStrategy] = "automatic"  # type: ignore[assignment]

    tangent_chain: Optional[bool] = None

    tolerance: LengthUnit

    type: Literal["solid3d_cut_edge_references"] = "solid3d_cut_edge_references"

    use_legacy: Optional[bool] = None

    version: Optional[EdgeCutVersion] = None


class OptionSolid3dCutEdges(KittyCadBaseModel):
    """Cut the list of given edges with the given cut parameters."""

    cut_type: CutTypeV2

    edge_ids: Optional[List[Uuid]] = []

    extra_face_ids: Optional[List[Uuid]] = []

    object_id: Uuid

    strategy: Optional[CutStrategy] = "automatic"  # type: ignore[assignment]

    tangent_chain: Optional[bool] = None

    tolerance: LengthUnit

    type: Literal["solid3d_cut_edges"] = "solid3d_cut_edges"

    use_legacy: Optional[bool] = None

    version: Optional[EdgeCutVersion] = None


class OptionFaceIsPlanar(KittyCadBaseModel):
    """Determines whether a brep face is planar and returns its surface-local planar axes if so"""

    object_id: Uuid

    type: Literal["face_is_planar"] = "face_is_planar"


class OptionFaceGetPosition(KittyCadBaseModel):
    """Determines a position on a brep face evaluated by parameters u,v"""

    object_id: Uuid

    type: Literal["face_get_position"] = "face_get_position"

    uv: Point2d


class OptionFaceGetCenter(KittyCadBaseModel):
    """Obtains the surface \"center of mass\""""

    object_id: Uuid

    type: Literal["face_get_center"] = "face_get_center"


class OptionFaceGetGradient(KittyCadBaseModel):
    """Determines the gradient (dFdu, dFdv) + normal vector on a brep face evaluated by parameters u,v"""

    object_id: Uuid

    type: Literal["face_get_gradient"] = "face_get_gradient"

    uv: Point2d


class OptionSendObject(KittyCadBaseModel):
    """Send object to front or back."""

    front: bool

    object_id: Uuid

    type: Literal["send_object"] = "send_object"


class OptionEntitySetOpacity(KittyCadBaseModel):
    """Set opacity of the entity."""

    entity_id: Uuid

    opacity: float

    type: Literal["entity_set_opacity"] = "entity_set_opacity"


class OptionEntityFade(KittyCadBaseModel):
    """Fade entity in or out."""

    duration_seconds: Optional[float] = 0.4

    entity_id: Uuid

    fade_in: bool

    type: Literal["entity_fade"] = "entity_fade"


class OptionMakePlane(KittyCadBaseModel):
    """Make a new plane"""

    clobber: bool

    hide: Optional[bool] = None

    origin: Point3d

    size: LengthUnit

    type: Literal["make_plane"] = "make_plane"

    x_axis: Point3d

    y_axis: Point3d


class OptionPlaneSetColor(KittyCadBaseModel):
    """Set the color of a plane."""

    color: Color

    plane_id: Uuid

    type: Literal["plane_set_color"] = "plane_set_color"


class OptionSetTool(KittyCadBaseModel):
    """Set the current tool."""

    tool: SceneToolType

    type: Literal["set_tool"] = "set_tool"


class OptionMouseMove(KittyCadBaseModel):
    """Send a mouse move event"""

    sequence: Optional[int] = None

    type: Literal["mouse_move"] = "mouse_move"

    window: Point2d


class OptionMouseClick(KittyCadBaseModel):
    """Send a mouse click event Updates modified/selected entities."""

    type: Literal["mouse_click"] = "mouse_click"

    window: Point2d


class OptionSketchModeDisable(KittyCadBaseModel):
    """Disable sketch mode. If you are sketching on a face, be sure to not disable sketch mode until you have extruded. Otherwise, your object will not be fused with the face."""

    type: Literal["sketch_mode_disable"] = "sketch_mode_disable"


class OptionGetSketchModePlane(KittyCadBaseModel):
    """Get the plane for sketch mode."""

    type: Literal["get_sketch_mode_plane"] = "get_sketch_mode_plane"


class OptionCurveSetConstraint(KittyCadBaseModel):
    """Get the plane for sketch mode."""

    constraint_bound: PathComponentConstraintBound

    constraint_type: PathComponentConstraintType

    object_id: Uuid

    type: Literal["curve_set_constraint"] = "curve_set_constraint"


class OptionEnableSketchMode(KittyCadBaseModel):
    """Sketch on some entity (e.g. a plane, a face)."""

    adjust_camera: bool

    animated: bool

    entity_id: Uuid

    ortho: bool

    planar_normal: Optional[Point3d] = None

    type: Literal["enable_sketch_mode"] = "enable_sketch_mode"


class OptionSetBackgroundColor(KittyCadBaseModel):
    """Set the background color of the scene."""

    color: Color

    type: Literal["set_background_color"] = "set_background_color"


class OptionSetCurrentToolProperties(KittyCadBaseModel):
    """Set the properties of the tool lines for the scene."""

    color: Optional[Color] = None

    type: Literal["set_current_tool_properties"] = "set_current_tool_properties"


class OptionSetDefaultSystemProperties(KittyCadBaseModel):
    """Set the default system properties used when a specific property isn't set."""

    backface_color: Optional[Color] = None

    color: Optional[Color] = None

    edge_3d_color: Optional[Color] = None

    highlight_color: Optional[Color] = None

    selection_color: Optional[Color] = None

    tolerance: Optional[Tolerance] = None

    type: Literal["set_default_system_properties"] = "set_default_system_properties"


class OptionCurveGetType(KittyCadBaseModel):
    """Get type of the given curve."""

    curve_id: Uuid

    type: Literal["curve_get_type"] = "curve_get_type"


class OptionCurveGetControlPoints(KittyCadBaseModel):
    """Get control points of the given curve."""

    curve_id: Uuid

    type: Literal["curve_get_control_points"] = "curve_get_control_points"


class OptionProjectEntityToPlane(KittyCadBaseModel):
    """Project an entity on to a plane."""

    entity_id: Optional[Uuid] = None

    entity_reference: Optional[EntityReference] = None

    plane_id: Uuid

    type: Literal["project_entity_to_plane"] = "project_entity_to_plane"

    use_plane_coords: bool


class OptionProjectPointsToPlane(KittyCadBaseModel):
    """Project a list of points on to a plane."""

    plane_id: Uuid

    points: List[Point3d]

    type: Literal["project_points_to_plane"] = "project_points_to_plane"

    use_plane_coords: bool


class OptionComputeOrthographicProjection(KittyCadBaseModel):
    """Compute an orthographic projection of one body without creating scene entities.

    The engine computes silhouettes and visibility; the client owns drawing layout, styling, picking, and conversion of source topology into KCL references. Returned lengths are in millimeters, independent of the session's length unit. The viewer is on the positive `frame.x_axis × frame.y_axis` side looking along the negative normal."""

    frame: PlanarFrame

    hidden_lines: Optional[ProjectionHiddenLineMode] = None

    object_id: Uuid

    resolution: Optional[int] = None

    tolerance: Optional[float] = None

    type: Literal["compute_orthographic_projection"] = "compute_orthographic_projection"


class OptionTakeSnapshot(KittyCadBaseModel):
    """Take a snapshot of the current view."""

    format: ImageFormat

    type: Literal["take_snapshot"] = "take_snapshot"


class OptionMakeAxesGizmo(KittyCadBaseModel):
    """Add a gizmo showing the axes."""

    clobber: bool

    gizmo_mode: bool

    type: Literal["make_axes_gizmo"] = "make_axes_gizmo"


class OptionPathGetInfo(KittyCadBaseModel):
    """Query the given path."""

    path_id: Uuid

    type: Literal["path_get_info"] = "path_get_info"


class OptionPathGetCurveUuidsForVertices(KittyCadBaseModel):
    """Obtain curve ids for vertex ids"""

    path_id: Uuid

    type: Literal["path_get_curve_uuids_for_vertices"] = (
        "path_get_curve_uuids_for_vertices"
    )

    vertex_ids: List[Uuid]


class OptionPathGetCurveUuid(KittyCadBaseModel):
    """Obtain curve id by index"""

    index: int

    path_id: Uuid

    type: Literal["path_get_curve_uuid"] = "path_get_curve_uuid"


class OptionPathGetVertexUuids(KittyCadBaseModel):
    """Obtain vertex ids for a path"""

    path_id: Uuid

    type: Literal["path_get_vertex_uuids"] = "path_get_vertex_uuids"


class OptionPathGetSketchTargetUuid(KittyCadBaseModel):
    """Obtain the sketch target id (if the path was drawn in sketchmode) for a path"""

    path_id: Uuid

    type: Literal["path_get_sketch_target_uuid"] = "path_get_sketch_target_uuid"


class OptionHandleMouseDragStart(KittyCadBaseModel):
    """Start dragging the mouse."""

    type: Literal["handle_mouse_drag_start"] = "handle_mouse_drag_start"

    window: Point2d


class OptionHandleMouseDragMove(KittyCadBaseModel):
    """Continue dragging the mouse."""

    sequence: Optional[int] = None

    type: Literal["handle_mouse_drag_move"] = "handle_mouse_drag_move"

    window: Point2d


class OptionHandleMouseDragEnd(KittyCadBaseModel):
    """Stop dragging the mouse."""

    type: Literal["handle_mouse_drag_end"] = "handle_mouse_drag_end"

    window: Point2d


class OptionRemoveSceneObjects(KittyCadBaseModel):
    """Remove scene objects."""

    object_ids: List[Uuid]

    type: Literal["remove_scene_objects"] = "remove_scene_objects"


class OptionPlaneIntersectAndProject(KittyCadBaseModel):
    """Utility method. Performs both a ray cast and projection to plane-local coordinates. Returns the plane coordinates for the given window coordinates."""

    plane_id: Uuid

    type: Literal["plane_intersect_and_project"] = "plane_intersect_and_project"

    window: Point2d


class OptionCurveGetEndPoints(KittyCadBaseModel):
    """Find the start and end of a curve."""

    curve_id: Uuid

    type: Literal["curve_get_end_points"] = "curve_get_end_points"


class OptionReconfigureStream(KittyCadBaseModel):
    """Reconfigure the stream."""

    bitrate: Optional[int] = None

    fps: int

    height: int

    type: Literal["reconfigure_stream"] = "reconfigure_stream"

    width: int


class OptionImportFiles(KittyCadBaseModel):
    """Import CAD files to the current scene.

    Send a request containing binary file data as a MsgPack-encoded message in a WebSocket binary frame.

    Note: These imports are non-editable. In the future we may expose a proprietary-to-KCL function to resolve this. The main intention today is to use imports as design references."""

    files: List[ImportFile]

    format: InputFormat3d

    type: Literal["import_files"] = "import_files"


class OptionSetSceneUnits(KittyCadBaseModel):
    """Set the units of the scene. For all following commands, the units will be interpreted as the given units. Any previously executed commands will not be affected or have their units changed. They will remain in the units they were originally executed in. If not set, engine units default to mm."""

    type: Literal["set_scene_units"] = "set_scene_units"

    unit: UnitLength


class OptionMass(KittyCadBaseModel):
    """Get the mass of entities in the scene or the default scene."""

    entity_ids: List[Uuid]

    material_density: float

    material_density_unit: UnitDensity

    output_unit: UnitMass

    type: Literal["mass"] = "mass"


class OptionDensity(KittyCadBaseModel):
    """Get the density of entities in the scene or the default scene."""

    entity_ids: List[Uuid]

    material_mass: float

    material_mass_unit: UnitMass

    output_unit: UnitDensity

    type: Literal["density"] = "density"


class OptionVolume(KittyCadBaseModel):
    """Get the volume of entities in the scene or the default scene."""

    entity_ids: List[Uuid]

    output_unit: UnitVolume

    type: Literal["volume"] = "volume"


class OptionCenterOfMass(KittyCadBaseModel):
    """Get the center of mass of entities in the scene or the default scene."""

    entity_ids: List[Uuid]

    output_unit: UnitLength

    type: Literal["center_of_mass"] = "center_of_mass"


class OptionSurfaceArea(KittyCadBaseModel):
    """Get the surface area of entities in the scene or the default scene."""

    entity_ids: List[Uuid]

    output_unit: UnitArea

    type: Literal["surface_area"] = "surface_area"


class OptionPhysicalProperties(KittyCadBaseModel):
    """Get mass, density, volume, center of mass, surface area, and bounding box together. Equivalent to querying each property separately for the same entities, while allowing the engine to share the intermediate geometry used by the calculations."""

    bounding_box_output_unit: UnitLength

    center_of_mass_output_unit: UnitLength

    density_output_unit: UnitDensity

    entity_ids: List[Uuid]

    mass_output_unit: UnitMass

    material_density: float

    material_density_unit: UnitDensity

    material_mass: float

    material_mass_unit: UnitMass

    surface_area_output_unit: UnitArea

    type: Literal["physical_properties"] = "physical_properties"

    volume_output_unit: UnitVolume


class OptionDefaultCameraFocusOn(KittyCadBaseModel):
    """Focus the default camera upon an object in the scene."""

    type: Literal["default_camera_focus_on"] = "default_camera_focus_on"

    uuid: Uuid


class OptionSetSelectionType(KittyCadBaseModel):
    """When you select some entity with the current tool, what should happen to the entity?"""

    selection_type: SceneSelectionType

    type: Literal["set_selection_type"] = "set_selection_type"


class OptionSetSelectionFilter(KittyCadBaseModel):
    """What kind of entities can be selected?"""

    filter: List[EntityType]

    type: Literal["set_selection_filter"] = "set_selection_filter"


class OptionSceneGetEntityIds(KittyCadBaseModel):
    """Get the ids of a given entity type."""

    filter: List[EntityType]

    skip: int

    take: int

    type: Literal["scene_get_entity_ids"] = "scene_get_entity_ids"


class OptionDefaultCameraSetOrthographic(KittyCadBaseModel):
    """Use orthographic projection."""

    type: Literal["default_camera_set_orthographic"] = "default_camera_set_orthographic"


class OptionDefaultCameraSetPerspective(KittyCadBaseModel):
    """Use perspective projection."""

    parameters: Optional[PerspectiveCameraParameters] = None

    type: Literal["default_camera_set_perspective"] = "default_camera_set_perspective"


class OptionDefaultCameraCenterToSelection(KittyCadBaseModel):
    """Updates the camera to center to the center of the current selection (or the origin if nothing is selected)"""

    camera_movement: Optional[CameraMovement] = "vantage"  # type: ignore[assignment]

    type: Literal["default_camera_center_to_selection"] = (
        "default_camera_center_to_selection"
    )


class OptionDefaultCameraCenterToScene(KittyCadBaseModel):
    """Updates the camera to center to the center of the current scene's bounds"""

    camera_movement: Optional[CameraMovement] = "vantage"  # type: ignore[assignment]

    type: Literal["default_camera_center_to_scene"] = "default_camera_center_to_scene"


class OptionZoomToFit(KittyCadBaseModel):
    """Fit the view to the specified object(s)."""

    animated: Optional[bool] = False

    object_ids: Optional[List[Uuid]] = []

    padding: Optional[float] = 0.0

    type: Literal["zoom_to_fit"] = "zoom_to_fit"


class OptionOrientToFace(KittyCadBaseModel):
    """Looks along the normal of the specified face (if it is planar!), and fits the view to it."""

    animated: Optional[bool] = False

    face_id: Uuid

    padding: Optional[float] = 0.0

    type: Literal["orient_to_face"] = "orient_to_face"


class OptionViewIsometric(KittyCadBaseModel):
    """Fit the view to the scene with an isometric view."""

    padding: Optional[float] = 0.0

    type: Literal["view_isometric"] = "view_isometric"


class OptionSolid3dGetExtrusionFaceInfo(KittyCadBaseModel):
    """Get a concise description of all of an extrusion's faces."""

    edge_id: Optional[Uuid] = None

    object_id: Uuid

    type: Literal["solid3d_get_extrusion_face_info"] = "solid3d_get_extrusion_face_info"


class OptionSolid3dGetAdjacencyInfo(KittyCadBaseModel):
    """Get a concise description of all of solids edges."""

    edge_id: Optional[Uuid] = None

    object_id: Uuid

    type: Literal["solid3d_get_adjacency_info"] = "solid3d_get_adjacency_info"


class OptionSelectClear(KittyCadBaseModel):
    """Clear the selection"""

    type: Literal["select_clear"] = "select_clear"


class OptionSelectEntity(KittyCadBaseModel):
    """Set the selection to exactly these entities (replaces previous selection). Empty array clears the selection."""

    entities: List[EntityReference]

    type: Literal["select_entity"] = "select_entity"


class OptionSelectGet(KittyCadBaseModel):
    """Find all IDs of selected entities"""

    type: Literal["select_get"] = "select_get"


class OptionGetNumObjects(KittyCadBaseModel):
    """Get the number of objects in the scene"""

    type: Literal["get_num_objects"] = "get_num_objects"


class OptionSetObjectTransform(KittyCadBaseModel):
    """Set the transform of an object."""

    object_id: Uuid

    transforms: List[ComponentTransform]

    type: Literal["set_object_transform"] = "set_object_transform"


class OptionBooleanUnion(KittyCadBaseModel):
    """Given a set of overlapping solids, create a new single solid.

    Most successful unions come from solids who's faces do not overlap aka non-coplanar.

    Failure cases: * A common failure is unsupported coincident faces try to be unioned.

    Warning cases: * When an element of the set doesn't overlap.

    Notable behaviors: * What appear to be coincident points will succeed and not give a \"no overlap\" warning, even if they're not. * Elements' top or bottom faces may not combine into one new face, which can seem like the union failed. You can tell they succeeded from side faces not extending into the original solids. * When exporting to STEP, if the above behavior is observed, will merged the faces."""

    separate_bodies: Optional[bool] = False

    solid_ids: List[Uuid]

    tolerance: LengthUnit

    type: Literal["boolean_union"] = "boolean_union"

    use_legacy: Optional[bool] = None


class OptionBooleanIntersection(KittyCadBaseModel):
    """Create a new solid from intersecting several other solids. In other words, the part of the input solids where they all overlap will be the output solid."""

    separate_bodies: Optional[bool] = False

    solid_ids: List[Uuid]

    tolerance: LengthUnit

    type: Literal["boolean_intersection"] = "boolean_intersection"

    use_legacy: Optional[bool] = None


class OptionBooleanSubtract(KittyCadBaseModel):
    """Given a target solid, subtract a set of \"tool solids\" to create a new solid.

    Most successful subtracts come from solids who's faces do not overlap aka non-coplanar.

    Prefer one `tool` over multiple when calling this feature.

    Failure cases: * A common failure is unsupported coplanar faces try to be unioned.

    Warning cases:

    Notable behaviors: If two tools occupy the same vertical range and overlap, like two cubes of the same height, the subtract of the first will cause the second tool to fail because the first leaves behind coplanar faces, causing an aforementioned failure case.

    Unlike `boolean_union`, if one tool in the set overlaps, any OTHER tool in the set that doesn't WILL NOT signal a non-overlap warning."""

    separate_bodies: Optional[bool] = False

    target_ids: List[Uuid]

    tolerance: LengthUnit

    tool_ids: List[Uuid]

    type: Literal["boolean_subtract"] = "boolean_subtract"

    use_legacy: Optional[bool] = None


class OptionBooleanImprint(KittyCadBaseModel):
    """Create a new non-manifold body by intersecting all the input bodies, cutting and splitting all the faces at the intersection boundaries."""

    body_ids: List[Uuid]

    keep_tools: Optional[bool] = False

    separate_bodies: Optional[bool] = False

    tolerance: LengthUnit

    tool_ids: Optional[List[Uuid]] = None

    type: Literal["boolean_imprint"] = "boolean_imprint"

    use_legacy: Optional[bool] = None


class OptionMakeOffsetPath(KittyCadBaseModel):
    """Make a new path by offsetting an object by a given distance. The new path's ID will be the ID of this command."""

    face_id: Optional[Uuid] = None

    object_id: Uuid

    offset: LengthUnit

    type: Literal["make_offset_path"] = "make_offset_path"


class OptionAddHoleFromOffset(KittyCadBaseModel):
    """Add a hole to a closed path by offsetting it a uniform distance inward."""

    object_id: Uuid

    offset: LengthUnit

    type: Literal["add_hole_from_offset"] = "add_hole_from_offset"


class OptionSetGridReferencePlane(KittyCadBaseModel):
    """Align the grid with a plane or a planar face."""

    grid_id: Uuid

    reference_id: Uuid

    type: Literal["set_grid_reference_plane"] = "set_grid_reference_plane"


class OptionSetGridScale(KittyCadBaseModel):
    """Set the scale of the grid lines in the video feed."""

    type: Literal["set_grid_scale"] = "set_grid_scale"

    units: UnitLength

    value: float


class OptionSetGridAutoScale(KittyCadBaseModel):
    """Set the grid lines to auto scale. The grid will get larger the further you zoom out, and smaller the more you zoom in."""

    type: Literal["set_grid_auto_scale"] = "set_grid_auto_scale"


class OptionSetOrderIndependentTransparency(KittyCadBaseModel):
    """Render transparent surfaces more accurately, but this might make rendering slower. Because it can interfere with runtime performance, it defaults to false."""

    enabled: Optional[bool] = None

    type: Literal["set_order_independent_transparency"] = (
        "set_order_independent_transparency"
    )


class OptionCreateRegion(KittyCadBaseModel):
    """Create a region bounded by the intersection of various paths. The region should have an ID taken from the ID of the 'CreateRegion' modeling command."""

    curve_clockwise: Optional[bool] = False

    intersection_index: Optional[int] = -1

    intersection_segment: Uuid

    object_id: Uuid

    segment: Uuid

    type: Literal["create_region"] = "create_region"

    version: Optional[RegionVersion] = None


class OptionToggleGraphics(KittyCadBaseModel):
    """Enable or disable graphics. Warning: enabling graphics slows down the engine."""

    graphics_enabled: bool

    type: Literal["toggle_graphics"] = "toggle_graphics"


class OptionCreatePlanarSurface(KittyCadBaseModel):
    """Create a planar surface bounded by the connection of various paths and curves. 'CreatePlanarSurface' modeling command."""

    curve_ids: List[Uuid]

    tolerance: LengthUnit

    type: Literal["create_planar_surface"] = "create_planar_surface"


class OptionRegionGetResolvableIntersectionInfo(KittyCadBaseModel):
    """Finds a suitable set of arguments that can be passed to CreateRegion to resolve this very region."""

    region_id: Uuid

    type: Literal["region_get_resolvable_intersection_info"] = (
        "region_get_resolvable_intersection_info"
    )


class OptionCreateRegionFromQueryPoint(KittyCadBaseModel):
    """Create a region with a query point. The region should have an ID taken from the ID of the 'CreateRegionFromQueryPoint' modeling command."""

    object_id: Uuid

    query_point: Point2d

    type: Literal["create_region_from_query_point"] = "create_region_from_query_point"

    version: Optional[RegionVersion] = None


class OptionRegionGetQueryPoint(KittyCadBaseModel):
    """Finds a suitable point inside the region for calling such that CreateRegionFromQueryPoint will generate an identical region."""

    region_id: Uuid

    type: Literal["region_get_query_point"] = "region_get_query_point"


class OptionSelectRegionFromPoint(KittyCadBaseModel):
    """The user clicked on a point in the window, returns the region the user clicked on, if any."""

    selected_at_window: Point2d

    type: Literal["select_region_from_point"] = "select_region_from_point"


class OptionBoundingBox(KittyCadBaseModel):
    """Get the smallest box that could contain the given parts."""

    entity_ids: List[Uuid]

    output_unit: Optional[UnitLength] = "mm"  # type: ignore[assignment]

    type: Literal["bounding_box"] = "bounding_box"


class OptionFeatureReport(KittyCadBaseModel):
    """Analyze manufacturing features of a solid in the current scene."""

    object_id: Uuid

    type: Literal["feature_report"] = "feature_report"


class OptionOffsetSurface(KittyCadBaseModel):
    """Offset a surface by a given distance."""

    distance: LengthUnit

    flip: bool

    surface_id: Uuid

    type: Literal["offset_surface"] = "offset_surface"


class OptionBeginExecution(KittyCadBaseModel):
    """Tell the engine you're beginning execution, and will be sending many API calls shortly. The engine will render your geometry in reduced detail, to make execution faster. Call EndExecution to restore high quality once you're done sending commands."""

    enable_render: bool

    type: Literal["begin_execution"] = "begin_execution"


class OptionEndExecution(KittyCadBaseModel):
    """Tell the engine you're finished execution, and it should resume rendering at high resolution."""

    type: Literal["end_execution"] = "end_execution"


class OptionClosestEdge(KittyCadBaseModel):
    """Returns the closest edge to this point."""

    closest_to: Point3d

    object_id: Optional[Uuid] = None

    type: Literal["closest_edge"] = "closest_edge"


class OptionSketchGetInfo(KittyCadBaseModel):
    """Gets debug information about a sketch"""

    path_id: ModelingCmdId

    type: Literal["sketch_get_info"] = "sketch_get_info"


class OptionSetKclVersion(KittyCadBaseModel):
    """Sets the KCL Version used by the engine."""

    kcl_version: KclVersion

    type: Literal["set_kcl_version"] = "set_kcl_version"


class OptionAnchorCreate(KittyCadBaseModel):
    """Create an anchor. Its ID is the ID of this command."""

    params: AnchorCreateParams

    type: Literal["anchor_create"] = "anchor_create"


class OptionAssemblySolve(KittyCadBaseModel):
    """Solve an assembly definition from a stored starting pose. Store the resulting pose under the client-assigned ID and return the pose with the solve status."""

    assembly_definition_id: Uuid

    pose_id_initial: Uuid

    pose_id_result: Uuid

    type: Literal["assembly_solve"] = "assembly_solve"


class OptionPartDefinitionCreate(KittyCadBaseModel):
    """Define a part. Its ID is the ID of this command."""

    body_id: Uuid

    type: Literal["part_definition_create"] = "part_definition_create"


class OptionAssemblyDefinitionCreate(KittyCadBaseModel):
    """Create an assembly definition with its children, constraints, and starting poses. The definition's ID is the ID of this command."""

    anchors: List[MateTarget]

    grounded_instance_id: Uuid

    mates: List[Mate]

    part_instances: List[PartInstanceCreateParams]

    poses: List[AssemblyPose]

    type: Literal["assembly_definition_create"] = "assembly_definition_create"


ModelingCmd = RootModel[
    Annotated[
        Union[
            OptionEngineUtilEvaluatePath,
            OptionStartPath,
            OptionMovePathPen,
            OptionExtendPath,
            OptionExtrude,
            OptionExtrudeToReference,
            OptionTwistExtrude,
            OptionSweep,
            OptionRevolve,
            OptionSolid3dShellFace,
            OptionSolid3dJoin,
            OptionSolid3dMultiJoin,
            OptionSurfaceBlend,
            OptionSolid3dGetEdgeUuid,
            OptionSolid3dGetFaceUuid,
            OptionSolid3dGetBodyType,
            OptionRevolveAboutEdge,
            OptionLoft,
            OptionClosePath,
            OptionCameraDragStart,
            OptionCameraDragMove,
            OptionCameraDragEnd,
            OptionDefaultCameraGetSettings,
            OptionDefaultCameraGetView,
            OptionDefaultCameraSetView,
            OptionDefaultCameraLookAt,
            OptionDefaultCameraPerspectiveSettings,
            OptionDefaultCameraZoom,
            OptionExport2d,
            OptionExport3d,
            OptionExport,
            OptionEntityGetParentId,
            OptionEntityGetNumChildren,
            OptionEntityGetChildUuid,
            OptionEntityGetIndex,
            OptionEntityGetPrimitiveIndex,
            OptionEntityDeleteChildren,
            OptionEntityGetAllChildUuids,
            OptionEntityGetSketchPaths,
            OptionEntityGetDistance,
            OptionEdgeGetLength,
            OptionEntityClone,
            OptionEntityLinearPatternTransform,
            OptionEntityLinearPattern,
            OptionEntityCircularPattern,
            OptionEntityMakeHelix,
            OptionEntityMakeHelixFromParams,
            OptionEntityMakeHelixFromEdge,
            OptionEntityMirrorAcross,
            OptionEntityMirror,
            OptionEntityMirrorAcrossEdge,
            OptionSelectWithPoint,
            OptionQueryEntityTypeWithPoint,
            OptionQueryEntityType,
            OptionSelectAdd,
            OptionSelectRemove,
            OptionSceneClearAll,
            OptionSelectReplace,
            OptionHighlightSetEntity,
            OptionHighlightSetEntities,
            OptionNewAnnotation,
            OptionUpdateAnnotation,
            OptionEdgeLinesVisible,
            OptionObjectVisible,
            OptionObjectIsHidden,
            OptionObjectBringToFront,
            OptionObjectSetMaterialParamsPbr,
            OptionObjectSetName,
            OptionGetEntityType,
            OptionSolid3dGetAllEdgeFaces,
            OptionSolid3dFlip,
            OptionSolid3dFlipFace,
            OptionSolid2dAddHole,
            OptionSolid3dGetAllOppositeEdges,
            OptionSolid3dGetOppositeEdge,
            OptionSolid3dGetNextAdjacentEdge,
            OptionSolid3dGetPrevAdjacentEdge,
            OptionSolid3dGetCommonEdge,
            OptionSolid3dFilletEdge,
            OptionSolid3dCutEdgeReferences,
            OptionSolid3dCutEdges,
            OptionFaceIsPlanar,
            OptionFaceGetPosition,
            OptionFaceGetCenter,
            OptionFaceGetGradient,
            OptionSendObject,
            OptionEntitySetOpacity,
            OptionEntityFade,
            OptionMakePlane,
            OptionPlaneSetColor,
            OptionSetTool,
            OptionMouseMove,
            OptionMouseClick,
            OptionSketchModeDisable,
            OptionGetSketchModePlane,
            OptionCurveSetConstraint,
            OptionEnableSketchMode,
            OptionSetBackgroundColor,
            OptionSetCurrentToolProperties,
            OptionSetDefaultSystemProperties,
            OptionCurveGetType,
            OptionCurveGetControlPoints,
            OptionProjectEntityToPlane,
            OptionProjectPointsToPlane,
            OptionComputeOrthographicProjection,
            OptionTakeSnapshot,
            OptionMakeAxesGizmo,
            OptionPathGetInfo,
            OptionPathGetCurveUuidsForVertices,
            OptionPathGetCurveUuid,
            OptionPathGetVertexUuids,
            OptionPathGetSketchTargetUuid,
            OptionHandleMouseDragStart,
            OptionHandleMouseDragMove,
            OptionHandleMouseDragEnd,
            OptionRemoveSceneObjects,
            OptionPlaneIntersectAndProject,
            OptionCurveGetEndPoints,
            OptionReconfigureStream,
            OptionImportFiles,
            OptionSetSceneUnits,
            OptionMass,
            OptionDensity,
            OptionVolume,
            OptionCenterOfMass,
            OptionSurfaceArea,
            OptionPhysicalProperties,
            OptionDefaultCameraFocusOn,
            OptionSetSelectionType,
            OptionSetSelectionFilter,
            OptionSceneGetEntityIds,
            OptionDefaultCameraSetOrthographic,
            OptionDefaultCameraSetPerspective,
            OptionDefaultCameraCenterToSelection,
            OptionDefaultCameraCenterToScene,
            OptionZoomToFit,
            OptionOrientToFace,
            OptionViewIsometric,
            OptionSolid3dGetExtrusionFaceInfo,
            OptionSolid3dGetAdjacencyInfo,
            OptionSelectClear,
            OptionSelectEntity,
            OptionSelectGet,
            OptionGetNumObjects,
            OptionSetObjectTransform,
            OptionBooleanUnion,
            OptionBooleanIntersection,
            OptionBooleanSubtract,
            OptionBooleanImprint,
            OptionMakeOffsetPath,
            OptionAddHoleFromOffset,
            OptionSetGridReferencePlane,
            OptionSetGridScale,
            OptionSetGridAutoScale,
            OptionSetOrderIndependentTransparency,
            OptionCreateRegion,
            OptionToggleGraphics,
            OptionCreatePlanarSurface,
            OptionRegionGetResolvableIntersectionInfo,
            OptionCreateRegionFromQueryPoint,
            OptionRegionGetQueryPoint,
            OptionSelectRegionFromPoint,
            OptionBoundingBox,
            OptionFeatureReport,
            OptionOffsetSurface,
            OptionBeginExecution,
            OptionEndExecution,
            OptionClosestEdge,
            OptionSketchGetInfo,
            OptionSetKclVersion,
            OptionAnchorCreate,
            OptionAssemblySolve,
            OptionPartDefinitionCreate,
            OptionAssemblyDefinitionCreate,
        ],
        Field(discriminator="type"),
    ]
]
