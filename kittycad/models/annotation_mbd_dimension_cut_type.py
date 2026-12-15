from enum import Enum


class AnnotationMbdDimensionCutType(str, Enum):
    """What kind of cut to measure"""  # noqa: E501

    """# Flat cut"""  # noqa: E501

    FLAT = "flat"

    """# Fillet cut"""  # noqa: E501

    FILLET = "fillet"

    def __str__(self) -> str:
        return str(self.value)
