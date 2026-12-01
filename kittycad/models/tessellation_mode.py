from enum import Enum


class TessellationMode(str, Enum):
    """Selects the purpose of the generated mesh."""  # noqa: E501

    """# Generate a mesh for visualization."""  # noqa: E501

    VISUAL = "visual"

    """# Generate a mesh with the accurate tessellation settings."""  # noqa: E501

    ACCURATE = "accurate"

    def __str__(self) -> str:
        return str(self.value)
