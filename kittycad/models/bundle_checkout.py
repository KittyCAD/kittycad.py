from typing import Optional

from ..models.bundle_purchase import BundlePurchase
from .base import KittyCadBaseModel


class BundleCheckout(KittyCadBaseModel):
    """The response to an authenticated payment submission."""

    client_secret: Optional[str] = None

    purchase: BundlePurchase
