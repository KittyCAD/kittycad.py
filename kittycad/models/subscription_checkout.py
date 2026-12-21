from ..models.subscription_checkout_status import SubscriptionCheckoutStatus
from .base import KittyCadBaseModel


class SubscriptionCheckout(KittyCadBaseModel):
    """A payment attempt, distinct from the plan currently in effect."""

    invoice_id: str

    status: SubscriptionCheckoutStatus
