import datetime
from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class AutoRepurchase(KittyCadBaseModel):
    """Consent, limits and progress for the current standard billing period."""

    approved_quote_id: Uuid

    authorization_id: Uuid

    bundle_id: Uuid

    credit_cents: int

    maximum_total_cents: int

    pause_reason: Optional[str] = None

    payment_method_id: str

    period_ends_at: datetime.datetime

    period_limit_cents: int

    period_spent_cents: int

    requested_at: Optional[datetime.datetime] = None

    terms_version: int
