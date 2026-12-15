from enum import Enum


class PurchaseStatus(str, Enum):
    """Current state of a Factory purchase."""  # noqa: E501

    """# Changed checkout terms require another explicit review."""  # noqa: E501

    REQUIRES_REVIEW = "requires_review"

    """# The invoice is paid. Collection does not move a fulfilled job back to production."""  # noqa: E501

    PAID = "paid"

    """# The buyer must authenticate the selected card before server confirmation."""  # noqa: E501

    REQUIRES_ACTION = "requires_action"

    """# Settlement remains pending at the provider."""  # noqa: E501

    PROCESSING = "processing"

    """# The payment was canceled and any reserved wallet credits were released."""  # noqa: E501

    DECLINED = "declined"

    def __str__(self) -> str:
        return str(self.value)
