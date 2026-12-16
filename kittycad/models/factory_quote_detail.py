from typing import Optional

from ..models.factory_customer_quote import FactoryCustomerQuote
from ..models.factory_payment_authorization import FactoryPaymentAuthorization
from ..models.factory_quote_preview import FactoryQuotePreview
from ..models.invoice import Invoice
from ..models.payment_method import PaymentMethod
from ..models.purchase_status import PurchaseStatus
from .base import KittyCadBaseModel


class FactoryQuoteDetail(KittyCadBaseModel):
    """A published customer offer and its current checkout amounts."""

    default_payment_method: Optional[PaymentMethod] = None

    legacy_invoice: Optional[Invoice] = None

    payment_attempt: Optional[FactoryPaymentAuthorization] = None

    payment_status: Optional[PurchaseStatus] = None

    pricing: FactoryQuotePreview

    quote: FactoryCustomerQuote
