from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class BundleQuoteRequest(KittyCadBaseModel):
    """Request a tax-inclusive price for one offer."""

    bundle_id: Uuid
