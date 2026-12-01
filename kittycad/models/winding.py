from enum import Enum


class Winding(str, Enum):
    """Direction of traversal around a planar curve, viewed from its positive normal."""  # noqa: E501

    """# Traverse counterclockwise, from local +X towards +Y."""  # noqa: E501

    COUNTERCLOCKWISE = "counterclockwise"

    """# Traverse clockwise, from local +X towards -Y."""  # noqa: E501

    CLOCKWISE = "clockwise"

    def __str__(self) -> str:
        return str(self.value)
