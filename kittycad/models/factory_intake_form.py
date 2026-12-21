from typing import Any, List, Optional

from ..models.factory_part_request import FactoryPartRequest
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryIntakeForm(KittyCadBaseModel):
    """Request payload for a Factory job submission. Sent as the multipart part named `body` (JSON); files are sent as additional multipart parts."""

    fields: Optional[Any] = None

    is_expedited: bool

    parts: Optional[List[FactoryPartRequest]] = None

    project_id: Optional[Uuid] = None

    shipping_address_revision_id: Uuid
