from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BundleApproval(KittyCadBaseModel):
    """Customer approval of a single checkout, including resuming authentication."""

    accept_prepaid_billing: bool

    authorized_amount_cents: int

    expected_payment_method_id: str

    quote_id: Uuid
