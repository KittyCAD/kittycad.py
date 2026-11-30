from typing import List, Literal, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.address_details import AddressDetails
from ..models.address_verification_field_error import AddressVerificationFieldError
from .base import KittyCadBaseModel


class OptionVerified(KittyCadBaseModel):
    """Corrected postal fields after successful delivery verification. Ask the customer to confirm changes before saving."""

    postal: AddressDetails

    status: Literal["verified"] = "verified"


class OptionInvalid(KittyCadBaseModel):
    """Provider validation details, including field-specific and plain-text errors."""

    code: str

    errors: List[AddressVerificationFieldError]

    message: str

    status: Literal["invalid"] = "invalid"


AddressVerificationResponse = RootModel[
    Annotated[
        Union[
            OptionVerified,
            OptionInvalid,
        ],
        Field(discriminator="status"),
    ]
]
