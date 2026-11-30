from typing import Optional

from .base import KittyCadBaseModel


class AddressVerificationFieldError(KittyCadBaseModel):
    """A field-specific failure reported by EasyPost address verification."""

    code: Optional[str] = None

    field: str

    message: str

    suggestion: Optional[str] = None
