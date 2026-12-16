from typing import Optional

from ..models.purchase_status import PurchaseStatus
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class PurchaseOutcome(KittyCadBaseModel):
    """Payment state returned to the authorized purchaser."""

    client_secret: Optional[str] = None

    credits_cents: int

    payment_attempt_id: Uuid

    status: PurchaseStatus
