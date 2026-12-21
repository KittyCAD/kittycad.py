from typing import Dict, List, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.client_metrics import ClientMetrics
from ..models.compression_type import CompressionType
from ..models.modeling_cmd import ModelingCmd
from ..models.modeling_cmd_id import ModelingCmdId
from ..models.modeling_cmd_req import ModelingCmdReq
from ..models.rtc_ice_candidate_init import RtcIceCandidateInit
from ..models.rtc_session_description import RtcSessionDescription
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class OptionTrickleIce(KittyCadBaseModel):
    """The trickle ICE candidate request."""

    candidate: RtcIceCandidateInit

    type: Literal["trickle_ice"] = "trickle_ice"


class OptionSdpOffer(KittyCadBaseModel):
    """The SDP offer request."""

    offer: RtcSessionDescription

    type: Literal["sdp_offer"] = "sdp_offer"


class OptionModelingCmdReq(KittyCadBaseModel):
    """The modeling command request."""

    cmd: ModelingCmd

    cmd_id: ModelingCmdId

    type: Literal["modeling_cmd_req"] = "modeling_cmd_req"


class OptionModelingCmdBatchReq(KittyCadBaseModel):
    """A sequence of modeling requests. If any request fails, following requests will not be tried."""

    batch_id: ModelingCmdId

    requests: List[ModelingCmdReq]

    responses: Optional[bool] = False

    type: Literal["modeling_cmd_batch_req"] = "modeling_cmd_batch_req"


class OptionPreviewExport(KittyCadBaseModel):
    """Capture scene geometry and return a 3DM export.

    By default, the capture runs at its place in the command stream. With an `execution_id`, it runs at the next eligible batch boundary of that KCL execution.

    On success, the server sends a binary MessagePack `export` response with the 3DM file in `resp.data.files`. If the encoded file exceeds `max_bytes`, the server sends a JSON text error with code `preview_too_large`."""

    compression: Optional[CompressionType] = None

    entity_ids: Optional[List[Uuid]] = []

    execution_id: Optional[Uuid] = None

    max_bytes: Optional[int] = None

    request_id: Uuid

    type: Literal["preview_export"] = "preview_export"


class OptionPing(KittyCadBaseModel):
    """The client-to-server Ping to ensure the WebSocket stays alive."""

    type: Literal["ping"] = "ping"


class OptionMetricsResponse(KittyCadBaseModel):
    """The response to a metrics collection request from the server."""

    metrics: ClientMetrics

    type: Literal["metrics_response"] = "metrics_response"


class OptionDebug(KittyCadBaseModel):
    """Return information about the connected instance"""

    type: Literal["debug"] = "debug"


class OptionHeaders(KittyCadBaseModel):
    """Authentication header request."""

    headers: Dict[str, str]

    type: Literal["headers"] = "headers"


WebSocketRequest = RootModel[
    Annotated[
        Union[
            OptionTrickleIce,
            OptionSdpOffer,
            OptionModelingCmdReq,
            OptionModelingCmdBatchReq,
            OptionPreviewExport,
            OptionPing,
            OptionMetricsResponse,
            OptionDebug,
            OptionHeaders,
        ],
        Field(discriminator="type"),
    ]
]
