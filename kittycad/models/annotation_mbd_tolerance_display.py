from enum import Enum


class AnnotationMbdToleranceDisplay(str, Enum):
    """Parameters for defining how a symmetric or asymmetric tolerance value is displayed within an AnnotationMbdBasicDimension"""  # noqa: E501

    """# Tolerance is displayed with plus/minus symbols (+/-/±)"""  # noqa: E501

    PLUS_MINUS = "plus_minus"

    """# Tolerance is displayed with a min/max limit range (two values)"""  # noqa: E501

    LIMITS = "limits"

    def __str__(self) -> str:
        return str(self.value)
