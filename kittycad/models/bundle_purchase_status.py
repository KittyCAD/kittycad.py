from enum import Enum


class BundlePurchaseStatus(str, Enum):
    """The current outcome of one bundle purchase."""  # noqa: E501

    """# The payment is pending or under review. Check failure before retrying."""  # noqa: E501

    PROCESSING = "processing"

    """# Resubmit the same approval on session. Complete any returned card challenge, then resubmit."""  # noqa: E501

    REQUIRES_ACTION = "requires_action"

    """# Credits were granted. Check failure for a subsequent reversal under review."""  # noqa: E501

    PAID = "paid"

    """# No credits were granted. A new purchase requires a new quote."""  # noqa: E501

    CANCELED = "canceled"

    def __str__(self) -> str:
        return str(self.value)
