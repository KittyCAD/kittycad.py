from .base import KittyCadBaseModel


class MlCopilotCloudSaveReceipt(KittyCadBaseModel):
    """Metadata acknowledged by the Projects API after a conditional save."""

    id: str

    revision: str
