from enum import Enum


class SubscriptionCheckoutStatus(str, Enum):
    """Outcome of the most recent subscription checkout."""  # noqa: E501

    """# Complete the invoice PaymentIntent using the returned action."""  # noqa: E501

    REQUIRES_ACTION = "requires_action"

    """# Stripe has not finished collecting payment or applying the change."""  # noqa: E501

    PROCESSING = "processing"

    """# Payment failed and the card cannot be used for this attempt."""  # noqa: E501

    DECLINED = "declined"

    """# The invoice was voided, the attempt expired or the subscription was canceled."""  # noqa: E501

    CANCELED = "canceled"

    """# Payment and the local subscription assignment are both confirmed."""  # noqa: E501

    ACTIVATED = "activated"

    def __str__(self) -> str:
        return str(self.value)
