from typing import List, Optional

from ..models.output_file import OutputFile
from .base import KittyCadBaseModel


class CodeOutput(KittyCadBaseModel):
    """Output of the code being executed."""

    output_files: Optional[List[OutputFile]] = None

    stderr: Optional[str] = ""

    stdout: Optional[str] = ""
