from .base import KittyCadBaseModel


class FactoryInvoiceLine(KittyCadBaseModel):
    """An item on a paid Factory invoice."""

    amount_cents: int

    description: str
