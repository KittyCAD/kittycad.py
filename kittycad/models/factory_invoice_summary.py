import datetime

from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class FactoryInvoiceSummary(KittyCadBaseModel):
    """A paid Factory invoice issued by Zoo. Amounts are in USD cents."""

    credits_applied_cents: int

    currency: str

    id: Uuid

    issued_at: datetime.datetime

    job_id: Uuid

    number: str

    quote_id: Uuid

    subtotal_cents: int

    tax_cents: int

    total_cents: int
