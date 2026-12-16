from typing import List, Optional

from ..models.factory_invoice_line import FactoryInvoiceLine
from ..models.factory_invoice_summary import FactoryInvoiceSummary
from .base import KittyCadBaseModel


class FactoryInvoiceDocument(KittyCadBaseModel):
    """A settled Zoo invoice and its itemized purchase."""

    invoice: FactoryInvoiceSummary

    lines: List[FactoryInvoiceLine]

    receipt_url: Optional[str] = None
