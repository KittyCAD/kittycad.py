from typing import Optional

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryPaymentAuthorization(KittyCadBaseModel):
    """Authorize only the reviewed price on the reviewed card."""

    authorized_amount_cents: int

    expected_payment_method_id: Optional[str] = None

    payment_attempt_id: Uuid

    tax_calculation_id: Optional[str] = None

    use_credits: bool
