from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BundleOffer(KittyCadBaseModel):
    """A currently available personal bundle. All amounts are USD cents."""

    allow_repurchase: bool

    bundle_id: Uuid

    credit_cents: int

    price_cents: int
