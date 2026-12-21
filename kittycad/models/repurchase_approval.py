from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class RepurchaseApproval(KittyCadBaseModel):
    """Explicit permission to buy the same bundle once per future depletion by metered usage. The saved card and maximum charge are taken from a completed manual purchase."""

    accept_automatic_charges: bool

    approved_quote_id: Uuid

    authorization_id: Uuid

    expected_payment_method_id: str

    maximum_total_cents: int

    period_limit_cents: int

    terms_version: int
