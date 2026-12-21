from typing import List

from ..models.submitted_part import SubmittedPart
from .base import KittyCadBaseModel


class SubmittedInputs(KittyCadBaseModel):
    """The order determines which part represents the job."""

    parts: List[SubmittedPart]
