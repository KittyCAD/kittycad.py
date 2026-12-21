import datetime
from typing import Optional

from ..models.bundle_purchase_status import BundlePurchaseStatus
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BundlePurchase(KittyCadBaseModel):
    """A purchase or attempt for this account, with no authentication secrets."""

    automatic: bool

    bundle_id: Uuid

    created_at: datetime.datetime

    credit_cents: int

    expires_at: datetime.datetime

    failure: Optional[str] = None

    payment_method_id: str

    quote_id: Uuid

    receipt_url: Optional[str] = None

    status: BundlePurchaseStatus

    tax_cents: int

    total_cents: int
