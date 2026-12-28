from typing import Any, Dict, List, Optional

from ..models.factory_part_request import FactoryPartRequest
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryRevisionForm(KittyCadBaseModel):
    """Staged customer-facing changes submitted as the JSON multipart part named `body`."""

    expected_version_id: Optional[Uuid] = None

    fields: Optional[Dict[str, Any]] = {}

    parts: Optional[List[FactoryPartRequest]] = None

    project_id: Optional[Uuid] = None

    removed_files: Optional[List[str]] = []
