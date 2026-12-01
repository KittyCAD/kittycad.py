from enum import Enum


class ProjectionCurveVisibility(str, Enum):
    """Visibility classification for a projected drawing curve."""  # noqa: E501

    """# Visible in the requested projection."""  # noqa: E501

    VISIBLE = "visible"

    """# Hidden behind other projected model geometry."""  # noqa: E501

    HIDDEN = "hidden"

    def __str__(self) -> str:
        return str(self.value)
