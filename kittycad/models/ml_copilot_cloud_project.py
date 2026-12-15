from .base import KittyCadBaseModel


class MlCopilotCloudProject(KittyCadBaseModel):
    """A saved cloud revision selected by the editor for this user turn."""

    expected_revision: str

    project_id: str
