from typing import Literal, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from .base import KittyCadBaseModel


class OptionPriced(KittyCadBaseModel):
    """"""

    path: str

    price_per_part_cents: int

    quantity: int

    status: Literal["priced"] = "priced"

    subtotal_cents: int


class OptionNotQuoted(KittyCadBaseModel):
    """"""

    path: str

    quantity: int

    reason: str

    status: Literal["not_quoted"] = "not_quoted"


FactoryCustomerQuoteLine = RootModel[
    Annotated[
        Union[
            OptionPriced,
            OptionNotQuoted,
        ],
        Field(discriminator="status"),
    ]
]
