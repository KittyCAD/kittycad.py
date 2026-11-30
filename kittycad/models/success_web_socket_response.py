from typing import Optional

from ..models.ok_web_socket_response_data import OkWebSocketResponseData
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class SuccessWebSocketResponse(KittyCadBaseModel):
    """Successful Websocket response."""

    request_id: Optional[Uuid] = None

    resp: OkWebSocketResponseData

    success: bool
