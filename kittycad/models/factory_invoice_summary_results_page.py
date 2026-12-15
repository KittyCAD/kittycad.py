from typing import List, Optional

from ..models.factory_invoice_summary import FactoryInvoiceSummary
from .base import KittyCadBaseModel


class FactoryInvoiceSummaryResultsPage(KittyCadBaseModel):
    """A single page of results"""

    items: List[FactoryInvoiceSummary]

    next_page: Optional[str] = None
