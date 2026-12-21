from .base import KittyCadBaseModel


class PublicBundleOffer(KittyCadBaseModel):
    """Public terms for a personal credit bundle. All amounts are USD cents."""

    credit_cents: int

    price_cents: int
