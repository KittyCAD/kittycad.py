import datetime

from ..models.bundle_offer import BundleOffer
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BundleQuote(KittyCadBaseModel):
    """Review these terms before authorizing a purchase. A quote does not charge a card."""

    card_brand: str

    card_last4: str

    expires_at: datetime.datetime

    offer: BundleOffer

    payment_method_id: str

    quote_id: Uuid

    tax_cents: int

    total_cents: int
