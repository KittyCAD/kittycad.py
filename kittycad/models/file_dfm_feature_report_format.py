from enum import Enum


class FileDfmFeatureReportFormat(str, Enum):
    """The input formats supported for DFM feature reports."""  # noqa: E501

    """# STEP (.step or .stp)."""  # noqa: E501

    STEP = "step"

    """# Rhino 3DM (.3dm)."""  # noqa: E501

    RHINO = "rhino"

    def __str__(self) -> str:
        return str(self.value)
