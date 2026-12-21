from typing import List, Optional

from ..models.auto_repurchase import AutoRepurchase
from ..models.bundle_offer import BundleOffer
from ..models.bundle_purchase import BundlePurchase
from .base import KittyCadBaseModel


class BundleOverview(KittyCadBaseModel):
    """The customer's current bundle billing state."""

    auto_repurchase: Optional[AutoRepurchase] = None

    offers: List[BundleOffer]

    prepaid: bool

    purchases: List[BundlePurchase]

    repurchase_terms_version: int
