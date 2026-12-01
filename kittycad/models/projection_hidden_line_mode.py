from enum import Enum


class ProjectionHiddenLineMode(str, Enum):
    """Controls whether hidden projected curves are included in a projection response."""  # noqa: E501

    """# Return only visible projected curves."""  # noqa: E501

    VISIBLE_ONLY = "visible_only"

    """# Return visible and hidden projected curves."""  # noqa: E501

    INCLUDE_HIDDEN = "include_hidden"

    def __str__(self) -> str:
        return str(self.value)
